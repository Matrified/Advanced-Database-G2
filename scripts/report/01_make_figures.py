"""Report figures for CIT6234 Assignment 1 (group G2 TT1L).

Draws:
  report/figures/fig_erd_3nf.png        logical ERD of the 3NF operational model
  report/figures/fig_star_schema.png    star schema (fact_order_line + dimensions)
  report/figures/fig_etl_flow.png       ETL workflow
  report/figures/fig_bench_storage.png  Task 4.8 timings (from evidence CSV)
  report/figures/fig_bench_optimisation.png  Task 5 timings (from evidence CSV)
  report/figures/fig_rag_metrics.png    Task 6 metrics (if eval_metrics.json exists)
All numbers come from files in evidence/.
"""
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
FIG = ROOT / "report" / "figures"
FIG.mkdir(parents=True, exist_ok=True)
BLUE = "#333333"
LIGHT = "#FFFFFF"
ORANGE = "#999999"
LIGHT_O = "#FFFFFF"
GREEN = "#666666"
GREY = "#555555"
INK = "#111111"


def box(ax, x, y, w, title, lines, edge=BLUE, fill=LIGHT, fs=8.5, tfs=9.5):
    line_h = 2.35
    h = 3.6 + line_h * len(lines)
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.25,rounding_size=0.8",
                                linewidth=1.4, edgecolor=edge, facecolor=fill))
    ax.text(x + 0.8, y + h - 1.0, title, fontsize=tfs, fontweight="bold", va="top", ha="left", color="#111111")
    for i, ln in enumerate(lines):
        wt = "bold" if ln.startswith("*") else "normal"
        txt = ln.lstrip("*")
        ax.text(x + 0.8, y + h - 3.1 - line_h * i, txt, fontsize=fs, va="top", ha="left",
                family="DejaVu Sans Mono", fontweight=wt, color="#222222")
    return (x, y, w, h)


def arrow(ax, start, end, label1="1", labelN="N", rad=0.0, both_n=False):
    ax.annotate("", xy=end, xytext=start,
                arrowprops=dict(arrowstyle="-|>", lw=1.4, color="#444444",
                                connectionstyle=f"arc3,rad={rad}"))
    mx, my = (start[0] + end[0]) / 2, (start[1] + end[1]) / 2
    if label1:
        ax.text(start[0] + (end[0] - start[0]) * 0.12, start[1] + (end[1] - start[1]) * 0.12 + 1.0,
                label1, fontsize=10, fontweight="bold", color=ORANGE)
    if labelN:
        ax.text(start[0] + (end[0] - start[0]) * 0.85, start[1] + (end[1] - start[1]) * 0.85 + 1.0,
                labelN, fontsize=10, fontweight="bold", color=ORANGE)


# ---------------------------------------------------------------- ERD (3NF)
def fig_erd():
    fig, ax = plt.subplots(figsize=(13, 8.6), dpi=200)
    ax.set_xlim(0, 100); ax.set_ylim(0, 92); ax.axis("off")

    u = box(ax, 2, 3, 27, "oltp_user", ["*PK user_id", "gender", "age_range"])
    c = box(ax, 2, 52, 27, "oltp_category", ["*PK cid3", "cid3_name", "cid2, cid2_name", "cid1, cid1_name"])
    it = box(ax, 36, 50, 28, "oltp_item", ["*PK item_id", "*FK cid3", "brand_code", "price", "item_name", "seg_name"])
    bl = box(ax, 70, 30, 28, "oltp_basket_line", ["*PK,FK user_id", "*PK,FK basket_datetime", "*PK,FK item_id", "quantity"])
    b = box(ax, 36, 10, 28, "oltp_basket", ["*PK,FK user_id", "*PK basket_datetime"])

    # category 1..N item
    arrow(ax, (29.3, 65), (35.7, 65))
    # item 1..N basket_line
    arrow(ax, (64.3, 66), (69.7, 46), label1="1", labelN="N")
    # basket 1..N basket_line
    arrow(ax, (64.3, 15.5), (69.7, 36), label1="1", labelN="N")
    # user 1..N basket
    arrow(ax, (29.3, 10), (35.7, 15), label1="1", labelN="N")

    ax.text(50, 90, "Operational 3NF model (ERD): M:N basket-item is resolved by oltp_basket_line",
            fontsize=11, ha="center", fontweight="bold")
    ax.text(50, 1.0, "PK = primary key, FK = foreign key. Source: JD.com IJCAI 2019 user_order; a basket is one user at one timestamp.",
            fontsize=8, ha="center", color=GREY)
    fig.savefig(FIG / "fig_erd_3nf.png", bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- star schema
def fig_star():
    fig, ax = plt.subplots(figsize=(13, 8.8), dpi=200)
    ax.set_xlim(0, 100); ax.set_ylim(0, 92); ax.axis("off")

    dd = box(ax, 1, 64, 24, "dim_date", ["*PK date_key", "full_date, day_name", "month, quarter, year", "is_weekend", "is_holiday", "holiday_name"])
    dt = box(ax, 28, 64, 21, "dim_time", ["*PK time_key", "hour_24, hour_label", "period_of_day", "is_evening_peak"])
    di = box(ax, 53, 64, 22, "dim_item", ["*PK item_key", "item_id, item_name", "brand_code", "listed_price", "price_band", "*FK category_key"])
    dc = box(ax, 79, 32, 20, "dim_category", ["*PK category_key", "cid1_name", "cid2_name", "cid3_name"])
    du = box(ax, 1, 28, 24, "dim_user", ["*PK user_key", "user_id", "gender_desc", "age_range", "age_band"])
    f = box(ax, 34, 28, 34, "fact_order_line", ["*PK,FK date_key, time_key", "*FK user_key, item_key", "quantity", "unit_price", "gross_amount", "year_month"])

    # fact box: x=34,y=28,w=34, h=3.6+2.35*6=17.7 -> top 45.7
    arrow(ax, (13, 63.7), (38, 45.9), label1="1", labelN="N")
    arrow(ax, (38.5, 63.7), (44, 45.9), label1="1", labelN="N")
    arrow(ax, (63, 63.7), (62, 45.9), label1="1", labelN="N")
    # dim_user sits left of the fact box: horizontal arrow, no crossing
    arrow(ax, (25.4, 36), (33.6, 36), label1="1", labelN="N")
    # snowflake: one dim_category -> many dim_item (dim_item.category_key)
    arrow(ax, (86, 45.6), (73, 63.7), label1="1", labelN="N")

    ax.text(50, 90, "Star schema: fact_order_line and five column-store dimensions",
            fontsize=11, ha="center", fontweight="bold")
    ax.text(50, 1.0, "Grain: one row = one item bought by one user in one basket (one JD user_order row). "
            "dim_item snowflakes to dim_category.",
            fontsize=8, ha="center", color=GREY)
    fig.savefig(FIG / "fig_star_schema.png", bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- ETL flow
def fig_etl():
    fig, ax = plt.subplots(figsize=(13, 6.2), dpi=200)
    ax.set_xlim(0, 100); ax.set_ylim(0, 60); ax.axis("off")

    src = box(ax, 1, 30, 18, "SOURCES", ["JD raw files:", "user (100,000)", "user_order (1,458,498)",
                                          "item_info (6,882,866)", "China State Council", "holiday schedule"], edge=GREY, fill="#ededed")
    ext = box(ax, 22, 30, 16, "EXTRACT", ["Python scripts", "read raw text", "split fields", "capture rejected", "rows in log"])
    tr = box(ax, 41, 30, 18, "TRANSFORM", ["fix 12,005 times", "reject 337 duplicates", "keep NULL price", "derive year_month", "build dims & keys"])
    ld = box(ax, 62, 30, 16, "LOAD", ["gsql COPY", "staging stg_*", "3NF oltp_*", "dimensions", "fact_order_line"])
    vr = box(ax, 81, 30, 18, "VERIFY", ["row count = 1,458,161", "orphan checks = 0", "date range check", "holiday rows = 31"], edge=GREEN, fill="#e2efda")
    rej = box(ax, 41, 3, 18, "DATA QUALITY LOG", ["reject_log.csv (435 rows)", "fix_log.csv (5,000 of 12,005)", "orphan items -> key 0", "(2,856 fact rows)"], edge=ORANGE, fill=LIGHT_O)
    for a, b in ((src, ext), (ext, tr), (tr, ld), (ld, vr)):
        arrow(ax, (a[0] + a[2] + 0.3, 40), (b[0] - 0.3, 40), label1="", labelN="")
    arrow(ax, (50, 29.5), (50, 24.5), label1="", labelN="")

    ax.text(50, 57, "ETL workflow: Extract -> Transform -> Load -> Verify",
            fontsize=11, ha="center", fontweight="bold")
    fig.savefig(FIG / "fig_etl_flow.png", bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- Task 4.8 chart
def fig_bench_storage():
    import statistics
    rows = list(csv.DictReader(open(ROOT / "evidence/benchmarks/task4_8_storage_times.csv", encoding="utf-8-sig")))
    queries = sorted({r["query"] for r in rows})
    engines = ["row", "column", "mot"]
    import numpy as np
    x = np.arange(len(queries))
    w = 0.26
    colors = {"row": "#333333", "column": "#888888", "mot": "#CCCCCC"}
    fig, ax = plt.subplots(figsize=(9, 4.8), dpi=200)
    for i, e in enumerate(engines):
        vals = []
        for q in queries:
            v = [float(r["total_runtime_ms"]) for r in rows if r["query"] == q and r["engine"] == e]
            vals.append(statistics.median(v) if v else 0)
        bars = ax.bar(x + (i - 1) * w, vals, w, label=e, color=colors.get(e.lower(), "#888888"), edgecolor="#111111", linewidth=0.5)
        for b, val in zip(bars, vals):
            ax.text(b.get_x() + b.get_width() / 2, val + 8, f"{val:.0f}", ha="center", fontsize=7.5)
    ax.set_xticks(x); ax.set_xticklabels(queries)
    ax.set_ylabel("median time (ms)")
    ax.set_title("Task 4.8: row-store vs column-store vs MOT (median of runs)")
    ax.legend(title="storage")
    ax.grid(axis="y", alpha=0.3)
    fig.savefig(FIG / "fig_bench_storage.png", bbox_inches="tight")
    plt.close(fig)


def fig_bench_opt():
    import statistics
    rows = list(csv.DictReader(open(ROOT / "evidence/benchmarks/task5_optimisation_times.csv", encoding="utf-8-sig")))
    stage_names = ["baseline", "indexes_only", "partitions_only", "both"]
    stages, vals = [], []
    for s in stage_names:
        v = [float(r["total_runtime_ms"]) for r in rows if r["stage"] == s]
        stages.append(s); vals.append(statistics.median(v))
    try:
        srows = list(csv.DictReader(open(ROOT / "evidence/benchmarks/task5_dop_supplement.csv", encoding="utf-8-sig")))
        for cfg in sorted({r["config"] for r in srows}):
            v = [float(r["total_runtime_ms"]) for r in srows if r["config"] == cfg]
            stages.append(cfg + " (query_dop=4)")
            vals.append(statistics.median(v))
    except FileNotFoundError:
        pass
    fig, ax = plt.subplots(figsize=(10, 4.6), dpi=200)
    cols_bar = ["#8c8c8c"] * 4 + [GREEN, GREEN]
    mono = ["#2E2E2E", "#4A4A4A", "#6B6B6B", "#8C8C8C", "#AFAFAF", "#D0D0D0"]
    bars = ax.bar(range(len(stages)), vals, color=mono[:len(stages)], edgecolor="#111111", linewidth=0.6)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 12, f"{v:.0f}", ha="center", fontsize=8)
    ax.set_xticks(range(len(stages))); ax.set_xticklabels(stages, rotation=15, ha="right", fontsize=8)
    ax.set_ylabel("median time (ms)")
    ax.set_title("Task 5: median query time by optimisation stage")
    ax.grid(axis="y", alpha=0.3)
    fig.savefig(FIG / "fig_bench_optimisation.png", bbox_inches="tight")
    plt.close(fig)


def fig_rag():
    p = ROOT / "evidence" / "rag" / "eval_metrics.json"
    if not p.exists():
        print("skip rag figure: no eval_metrics.json yet")
        return
    m = json.loads(p.read_text(encoding="utf-8"))
    import numpy as np
    metrics = ["recall5", "mrr", "ndcg10"]
    labels = ["Recall@5", "MRR", "NDCG@10"]
    x = np.arange(len(metrics)); w = 0.35
    fig, ax = plt.subplots(figsize=(8, 4.4), dpi=200)
    v = [m["vector"][k] for k in metrics]
    b = [m["bm25"][k] for k in metrics]
    b1 = ax.bar(x - w / 2, v, w, label="DataVec HNSW (all-minilm)", color="#333333", edgecolor="#111111", linewidth=0.6)
    b2 = ax.bar(x + w / 2, b, w, label="BM25 (openGauss)", color="#BBBBBB", edgecolor="#111111", linewidth=0.6, hatch="//")
    for bars in (b1, b2):
        for bar in bars:
            ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.015, f"{bar.get_height():.3f}",
                    ha="center", fontsize=8)
    ax.set_xticks(x); ax.set_xticklabels(labels)
    ax.set_ylim(0, 1.1)
    ax.set_title(f"Task 6.4: retrieval quality on {m['questions_evaluated']} held-out NQ questions")
    ax.legend(); ax.grid(axis="y", alpha=0.3)
    fig.savefig(FIG / "fig_rag_metrics.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    # The 3NF ERD, star schema and ETL diagram are now drawn in draw.io
    # (scripts/report/03_make_diagrams.py -> diagrams/source, exported to report/figures).
    fig_bench_storage()
    fig_bench_opt()
    fig_rag()
    for f in sorted(FIG.glob("*.png")):
        print(f.name, f.stat().st_size)
