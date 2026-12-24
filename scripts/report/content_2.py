"""Report content: Tasks 4, 5, 6, 7, references and appendices."""
import csv
import json
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIGS = ROOT / "report" / "figures"
BENCH = ROOT / "evidence" / "benchmarks"
RAG = ROOT / "evidence" / "rag"


def _csv(name):
    return list(csv.DictReader(open(BENCH / name, encoding="utf-8-sig")))


def med(rows, key_col, key):
    v = [float(r["total_runtime_ms"]) for r in rows if r[key_col] == key]
    return statistics.median(v)


def task4(b):
    b.h1("Task 4: SQL Implementation [25 marks]")
    b.p("All objects run on openGauss 7.0.0 against database cit6234. Every script is in sql/ and every "
        "output was saved in logs/ (the logs start with the SQL that produced them).", italic=True)

    # 4.1
    b.h2("4.1 Stored Procedure [1 mark]")
    b.p("Recurring task: at the start of each month the category manager needs a ranked revenue report "
        "for the previous month. The procedure sp_monthly_category_report(p_year_month INT, "
        "p_min_revenue NUMERIC) aggregates fact_order_line for one month, ranks the categories, removes "
        "groups below the revenue floor, and writes the result to the table report_monthly_category. "
        "The report is reusable: another month or another revenue floor needs only new parameter values.")
    b.code("""CALL sp_monthly_category_report(201811, 1000000);

SELECT year_month, revenue_rank, category, order_lines, units, revenue_cny, buyers
FROM report_monthly_category
ORDER BY revenue_rank
LIMIT 5;""")
    b.table(
        ["Rank", "Category (top level)", "Order lines", "Units", "Revenue (CNY)", "Buyers"],
        [["1", "家用电器 (home appliances)", "9,415", "10,434", "11,974,338.31", "6,578"],
         ["2", "电脑、办公 (computers, office)", "10,806", "16,775", "6,643,046.86", "5,173"],
         ["3", "手机通讯 (phones, telecom)", "6,335", "7,097", "4,208,295.32", "4,445"],
         ["4", "食品饮料 (food, drinks)", "40,212", "76,424", "3,112,087.58", "8,969"],
         ["5", "母婴 (mother and baby)", "11,884", "18,465", "2,551,569.02", "4,389"]],
        widths=[0.45, 1.65, 0.72, 0.72, 1.15, 0.78], font=8.5,
        caption="Output of sp_monthly_category_report for November 2018 (first 5 rows)")
    b.shot("S12_task4_sp_output.png", "Stored procedure output: report_monthly_category rows for November 2018", width=6.2)

    # 4.2
    b.h2("4.2 Trigger for Automation [1 mark]")
    b.p("Business rule: an order line above 100 units must be flagged for review; an order line above "
        "500 units is not allowed and needs manager approval. The trigger trg_flag_large_order fires "
        "BEFORE INSERT ON oltp_basket_line. For quantity > 500 it raises an error that cancels the insert; "
        "for quantity > 100 it inserts a row with action FLAGGED_FOR_REVIEW into order_audit_log.")
    b.code("""SELECT COUNT(*) AS before_rows FROM oltp_basket_line
WHERE basket_datetime = TIMESTAMP '2019-02-18 23:59:59';        -- 0

BEGIN;
INSERT INTO oltp_basket_line VALUES (0, TIMESTAMP '2019-02-18 23:59:59', 4803330, 150);
-- trigger writes: 1 | 0 | 4803330 | 150 | FLAGGED_FOR_REVIEW
INSERT INTO oltp_basket_line VALUES (0, TIMESTAMP '2019-02-18 23:59:59', 6743054, 600);
-- ERROR: Order line quantity 600 is above the 500 unit limit. Manager approval is required.
SELECT COUNT(*) FROM oltp_basket_line
WHERE basket_datetime = TIMESTAMP '2019-02-18 23:59:59';        -- 1 (the 150-unit line only)
ROLLBACK;
SELECT COUNT(*) FROM oltp_basket_line
WHERE basket_datetime = TIMESTAMP '2019-02-18 23:59:59';        -- 0 after rollback""")
    b.table(
        ["Stage", "Result"],
        [["Before", "0 rows on the test basket timestamp"],
         ["Insert 150 units", "Row accepted; audit row: FLAGGED_FOR_REVIEW"],
         ["Insert 600 units", "ERROR: quantity is above the 500 unit limit; no row inserted (still 1)"],
         ["After rollback", "0 rows; no synthetic business row is kept in the database"]],
        widths=[1.4, 5.0], font=8.5,
        caption="Trigger demonstration with controlled, rolled-back transactions")
    b.shot("S13_task4_trigger.png",
           "Trigger demo: before (0 rows), after 150-unit flag, 600-unit error, rollback to 0 rows", width=6.2)

    # 4.3
    b.h2("4.3 User-Defined Function [1 mark]")
    b.p("KPI: demand label of an item. fn_item_performance(p_item_key INT) sums the units and revenue of "
        "the item and returns a category word (for example 'Best seller', 'Steady seller', 'Slow mover'), "
        "so managers can filter items by demand class without writing the aggregation themselves. It is "
        "non-trivial because it reads the fact table, aggregates it and applies CASE thresholds.")
    b.code("""SELECT t.item_id, t.item_name, t.units_sold, t.order_lines,
       fn_item_performance(t.item_key) AS demand_label
FROM ( SELECT i.item_key, i.item_id, i.item_name, SUM(f.quantity) AS units_sold,
              COUNT(*) AS order_lines
       FROM fact_order_line f JOIN dim_item i ON f.item_key = i.item_key
       WHERE i.item_key <> 0
       GROUP BY i.item_key, i.item_id, i.item_name
       ORDER BY units_sold DESC LIMIT 8 ) t;

   item_id   | units_sold | order_lines | demand_label
-------------+------------+-------------+--------------
     2922989 |       2126 |        1172 | Best seller   (蒙牛 特仑苏 纯牛奶 250ml*16 礼盒装)""")
    b.shot("S14_task4_function.png", "User-defined function fn_item_performance output for the 8 best-selling items", width=6.2)

    # 4.4
    b.h2("4.4 Complex Query [1 mark]")
    b.p("The query answers a quarterly category review for Q4 2018. It joins five tables (fact_order_line, "
        "dim_date, dim_user, dim_item, dim_category), filters with WHERE (year 2018, quarter 4, known "
        "category, known price), and uses CASE to put every category into an action segment: "
        "'Invest - expand range' (revenue >= 5,000,000 CNY and average listed price >= 150), "
        "'Monitor - keep stock' (revenue >= 1,500,000) or 'Review - low value'. It returns 38 rows, one "
        "per top-level category.")
    b.code("""SELECT c.cid1_name AS category, COUNT(*) AS order_lines, SUM(f.quantity) AS units,
       ROUND(SUM(f.gross_amount), 2) AS revenue_cny, COUNT(DISTINCT f.user_key) AS buyers,
       ROUND(AVG(i.listed_price), 2) AS avg_listed_price,
       CASE WHEN SUM(f.gross_amount) >= 5000000 AND AVG(i.listed_price) >= 150
                 THEN 'Invest - expand range'
            WHEN SUM(f.gross_amount) >= 1500000 THEN 'Monitor - keep stock'
            ELSE 'Review - low value' END AS action_segment
FROM fact_order_line f
JOIN dim_date d ON f.date_key = d.date_key
JOIN dim_user u ON f.user_key = u.user_key
JOIN dim_item i ON f.item_key = i.item_key
JOIN dim_category c ON i.category_key = c.category_key
WHERE d.year = 2018 AND d.quarter = 4 AND c.category_key <> 0 AND i.listed_price IS NOT NULL
GROUP BY c.cid1_name
ORDER BY revenue_cny DESC;""")
    b.table(
        ["Category", "Order lines", "Units", "Revenue (CNY)", "Buyers", "Avg listed price", "Action segment"],
        [["家用电器", "22,854", "26,450", "25,332,802.36", "13,967", "1,044.34", "Invest - expand range"],
         ["电脑、办公", "26,607", "40,545", "14,388,421.47", "10,659", "494.06", "Invest - expand range"]],
        widths=[0.85, 0.65, 0.65, 1.05, 0.6, 0.8, 1.25], font=8.0,
        caption="Complex query output for Q4 2018 (top 2 of 38 rows)")
    b.rich([("Manager action (one sentence): ", {"bold": True}),
            ("increase stock and widen the product range for the Invest categories (home appliances and "
             "computers/office), keep stock steady for Monitor categories, and cut or re-price Review "
             "categories.", {})])
    b.shot("S15_task4_complex_query.png", "Complex query output: 38 category rows with CASE action segments", width=6.2)

    # 4.5
    b.h2("4.5 Group By and Advanced Grouping [1 mark]")
    b.p("The report uses GROUP BY ROLLUP (category, price_band) for 2018, with COALESCE to replace the "
        "NULL labels that ROLLUP produces ('All categories' and 'All price bands'), HAVING SUM(quantity) "
        ">= 5000 to remove tiny groups, and the aggregates COUNT, SUM and AVG. It returns 85 rows: detail "
        "rows, subtotal rows per category and grand total rows. No raw NULL appears in the label columns.")
    b.code("""SELECT COALESCE(c.cid1_name, 'All categories')   AS category,
       COALESCE(i.price_band, 'All price bands')  AS price_band,
       COUNT(*) AS order_lines, SUM(f.quantity) AS units,
       ROUND(SUM(f.gross_amount), 2) AS revenue_cny, ROUND(AVG(f.unit_price), 2) AS avg_unit_price
FROM fact_order_line f
JOIN dim_date d ON f.date_key = d.date_key
JOIN dim_item i ON f.item_key = i.item_key
JOIN dim_category c ON i.category_key = c.category_key
WHERE d.year = 2018 AND c.category_key <> 0 AND i.price_band <> 'Unknown'
GROUP BY ROLLUP (c.cid1_name, i.price_band)
HAVING SUM(f.quantity) >= 5000
ORDER BY category, price_band;   -- 85 rows (detail + subtotals + grand total)""")
    b.shot("S16_task4_rollup.png", "ROLLUP output: category x price-band rows with COALESCE subtotal labels", width=6.2)

    # 4.6
    b.h2("4.6 View [1 mark]")
    b.p("The view vw_monthly_category_revenue joins fact_order_line, dim_date and dim_category to answer "
        "one manager question: which top-level categories earn the most revenue each month, from how many "
        "buyers. The view has a comment (COMMENT ON VIEW) with the business question, so the manager can "
        "query a friendly name without writing joins.")
    b.code("""CREATE VIEW vw_monthly_category_revenue AS
SELECT d.year_month, d.month_name, c.cid1_name AS category,
       COUNT(*) AS order_lines, SUM(f.quantity) AS units,
       ROUND(SUM(f.gross_amount), 2) AS revenue_cny, COUNT(DISTINCT f.user_key) AS buyers
FROM fact_order_line f
JOIN dim_date d ON f.date_key = d.date_key
JOIN dim_item i ON f.item_key = i.item_key
JOIN dim_category c ON i.category_key = c.category_key
WHERE c.category_key <> 0
GROUP BY d.year_month, d.month_name, c.cid1_name;

SELECT year_month, month_name, category, order_lines, units, revenue_cny, buyers
FROM vw_monthly_category_revenue
WHERE year_month = 201811 ORDER BY revenue_cny DESC LIMIT 5;""")
    b.table(
        ["year_month", "month_name", "category", "order_lines", "units", "revenue_cny", "buyers"],
        [["201811", "November", "家用电器", "9,415", "10,434", "11,974,338.31", "6,578"],
         ["201811", "November", "电脑、办公", "10,806", "16,775", "6,643,046.86", "5,173"],
         ["201811", "November", "手机通讯", "6,335", "7,097", "4,208,295.32", "4,445"],
         ["201811", "November", "食品饮料", "40,212", "76,424", "3,112,087.58", "8,969"],
         ["201811", "November", "母婴", "11,884", "18,465", "2,551,569.02", "4,389"]],
        widths=[0.7, 0.8, 1.0, 0.75, 0.65, 1.1, 0.65], font=8.0,
        caption="View output: November 2018 top 5 categories from vw_monthly_category_revenue")
    b.shot("S17_task4_view.png", "View output and the COMMENT ON VIEW text from pg_description", width=6.2)

    # 4.7
    b.h2("4.7 Advanced SQL Feature [1 mark]")
    b.p("Problem: the category manager needs the month-over-month revenue trend and the rank of every "
        "category inside each month, on one row, without a self-join. The query uses a CTE, LAG() "
        "OVER (PARTITION BY category ORDER BY year_month) to fetch the previous month, the growth "
        "percentage, and RANK() OVER (PARTITION BY year_month ORDER BY revenue DESC) for the monthly rank. "
        "It returns 65 rows (top 5 categories x 13 months).")
    b.code("""WITH monthly AS (
    SELECT d.year_month AS year_month, c.cid1_name AS category, SUM(f.gross_amount) AS revenue_cny
    FROM fact_order_line f
    JOIN dim_date d ON f.date_key = d.date_key
    JOIN dim_item i ON f.item_key = i.item_key
    JOIN dim_category c ON i.category_key = c.category_key
    WHERE c.category_key <> 0
    GROUP BY d.year_month, c.cid1_name
)
SELECT m.category, m.year_month, ROUND(m.revenue_cny, 2) AS revenue_cny,
       ROUND(LAG(m.revenue_cny) OVER (PARTITION BY m.category ORDER BY m.year_month), 2) AS prev_month_revenue,
       ROUND(100 * (m.revenue_cny - LAG(m.revenue_cny) OVER (PARTITION BY m.category ORDER BY m.year_month))
             / NULLIF(LAG(m.revenue_cny) OVER (PARTITION BY m.category ORDER BY m.year_month), 0), 1) AS mom_growth_pct,
       RANK() OVER (PARTITION BY m.year_month ORDER BY m.revenue_cny DESC) AS category_rank_in_month
FROM monthly m
WHERE m.category IN (SELECT category FROM monthly GROUP BY category ORDER BY SUM(revenue_cny) DESC LIMIT 5)
ORDER BY m.category, m.year_month;""")
    b.p("Result example (食品饮料, the food and drinks category): October 2018 revenue 1,754,335.60 CNY, "
        "November 2018 revenue 3,112,087.58 CNY, growth +77.4 %, rank 4 in that month. The window function "
        "avoids a self-join and keeps the previous-month value on the same row, which is what a manager "
        "reads in a trend table.")
    b.shot("S18_task4_window.png", "Window function output: LAG previous-month revenue, growth % and RANK per month", width=6.2)

    # 4.8
    b.h2("4.8 Row vs. Column vs. MOT Storage Comparison [12 marks]")
    b.h3("Setup")
    b.p("Three tables with the same columns and the same real data (1,458,161 order lines) were created: "
        "fact_order_line_row (row-store), fact_order_line_col (column-store) and fact_order_line_mot "
        "(memory-optimised table, MOT). The amount columns are DOUBLE PRECISION in all three copies "
        "because the MOT engine raises 'value overflows numeric format' on large NUMERIC aggregates, and "
        "the three copies must be identical for a fair comparison. MOT index columns are NOT NULL. Each "
        "query was run four times and the median of the 'Total runtime' from EXPLAIN (ANALYZE) is reported.")
    b.h3("Three query types")
    b.table(
        ["Query", "Type", "What it does"],
        [["Q1", "Aggregation (SUM, COUNT, GROUP BY)", "Monthly revenue report: GROUP BY year_month with COUNT(*), SUM(quantity), SUM(gross_amount)"],
         ["Q2", "Selective column query with filtering", "High-value lines in Nov 2018: WHERE year_month = 201811 AND gross_amount >= 5000, ORDER BY gross_amount DESC LIMIT 100"],
         ["Q3", "Full table scan with multiple aggregations", "Annual BI summary: COUNT(*), SUM(quantity), AVG(quantity), MIN/MAX(unit_price), SUM and AVG(gross_amount)"]],
        widths=[0.5, 1.65, 4.25], font=8.0,
        caption="Query types used in the storage-engine comparison (sql/storage_benchmarks/03_queries_template.sql)")
    b.code("""EXPLAIN (ANALYZE, TIMING ON)
SELECT year_month, COUNT(*) AS order_lines, SUM(quantity) AS units,
       CAST(SUM(gross_amount) AS NUMERIC(18,2)) AS revenue_cny
FROM fact_order_line_col          -- replaced by _row / _mot by the driver script
GROUP BY year_month
ORDER BY year_month;""")
    b.p("Method: scripts/etl/04_bench_storage.py substitutes the table name in the template, runs the "
        "query four times on each engine, parses 'Total runtime: X ms' and saves every run to "
        "evidence/benchmarks/task4_8_storage_times.csv. The full EXPLAIN ANALYZE plans are in "
        "logs/bench_<engine>_run1..4.out.")
    b.h3("Measured execution time (median of runs)")
    rows = _csv("task4_8_storage_times.csv")
    qnames = [("Q1", "Q1 Aggregation"), ("Q2", "Q2 Selective filter"), ("Q3", "Q3 Full scan")]
    trows = []
    for q, label in qnames:
        trows.append([label,
                      f"{med(rows, 'query', q) if False else statistics.median([float(r['total_runtime_ms']) for r in rows if r['engine']=='row' and r['query']==q]):,.2f}",
                      f"{statistics.median([float(r['total_runtime_ms']) for r in rows if r['engine']=='column' and r['query']==q]):,.2f}",
                      f"{statistics.median([float(r['total_runtime_ms']) for r in rows if r['engine']=='mot' and r['query']==q]):,.2f}"])
    b.table(
        ["Query type", "Row-store (ms)", "Column-store (ms)", "MOT (ms)"],
        trows,
        widths=[2.1, 1.4, 1.5, 1.3], font=9.0,
        caption="Task 4.8 median total runtime in milliseconds (4 runs, EXPLAIN ANALYZE)")
    b.fig(FIGS / "fig_bench_storage.png",
          "Task 4.8: median total runtime for the three query types on row-store, column-store and MOT",
          width=5.9)
    b.h3("EXPLAIN ANALYZE evidence")
    b.shot("S19_task4_explain_row.png", "EXPLAIN ANALYZE output on the row-store table (Q1-Q3)", width=6.2)
    b.shot("S20_task4_explain_column.png", "EXPLAIN ANALYZE output on the column-store table (Q1-Q3)", width=6.2)
    b.shot("S21_task4_explain_mot.png", "EXPLAIN ANALYZE output on the MOT table (Q1-Q3)", width=6.2)
    b.shot("S22_task4_storage_table.png", "Timing table saved by the benchmark script (task4_8_storage_times.csv)", width=5.8)
    b.h3("Analysis")
    b.p("The column-store table is about 10 to 12 times faster than the row-store table on all three "
        "queries: Q1 40.33 ms vs 398.26 ms, Q2 27.46 ms vs 123.29 ms, Q3 60.61 ms vs 754.56 ms. A "
        "column-store reads only the columns used by the query (for example year_month, quantity, "
        "gross_amount) and compresses them, so it touches far fewer data pages than a row-store that reads "
        "whole rows. Q3, which aggregates almost every measure over the full table, shows the largest "
        "gap.")
    b.p("MOT is the slowest engine for these scans (Q1 433.23 ms, Q2 177.92 ms, Q3 810.32 ms). MOT is an "
        "in-memory engine designed for short, high-contention point operations (single-row lookups and "
        "updates on small hot tables), and it has no column-store scan and no compression. For a 1.46 "
        "million-row analytical scan its per-row access cost is higher than the disk-based engines here.")
    b.h3("Final conclusion [3 marks]")
    b.rich([("Recommendation: ", {"bold": True}),
            ("use column-store tables for the fact table and for dimensions that are scanned and "
             "aggregated in reports (our fact_order_line and all five dimensions), because they are 10-12 "
             "times faster on the OLAP workload; use MOT only for small, hot tables with short "
             "primary-key operations and high concurrency, not for large aggregations; and keep row-store "
             "tables for the normal OLTP tables (oltp_user, oltp_basket, oltp_basket_line) where "
             "single-row inserts and updates dominate.", {})])


def task5(b):
    b.h1("Task 5: Performance Optimization [10 marks]")
    b.p("Target query: the Task 4.4 complex query (five tables, CASE action segments) with an explicit "
        "month filter on the fact table, f.year_month BETWEEN 201810 AND 201812, which gives the same "
        "answer as year = 2018 AND quarter = 4 and lets partition pruning work. The query is run on the "
        "real 1,458,161-row fact table; the script scripts/etl/05_bench_task5.py runs each stage four "
        "times and saves the median.")

    b.h2("5.1 Indexing Strategy")
    b.p("Indexes on the fact table and the item dimension (sql/optimisation/02_create_indexes.sql):")
    b.table(
        ["Index", "Table / column", "Why this column"],
        [["idx_fact_order_line_date", "fact_order_line (date_key)", "Most reports filter by calendar period (month, quarter, year)."],
         ["idx_fact_order_line_year_month", "fact_order_line (year_month)", "Monthly filters and the partition key of the partitioned copy."],
         ["idx_fact_order_line_user", "fact_order_line (user_key)", "Buyer counts (COUNT(DISTINCT user_key)) and per-buyer analysis."],
         ["idx_fact_order_line_item", "fact_order_line (item_key)", "Joins to dim_item and product-level reports."],
         ["idx_dim_item_category", "dim_item (category_key)", "Join from the small item dimension to dim_category."]],
        widths=[1.75, 1.7, 3.0], font=8.5,
        caption="Indexes created for the optimisation experiment")
    b.code("""CREATE INDEX idx_fact_order_line_date       ON fact_order_line (date_key);
CREATE INDEX idx_fact_order_line_year_month ON fact_order_line (year_month);
CREATE INDEX idx_fact_order_line_user       ON fact_order_line (user_key);
CREATE INDEX idx_fact_order_line_item       ON fact_order_line (item_key);
CREATE INDEX idx_dim_item_category          ON dim_item (category_key);""")

    b.h2("5.2 Partitioning Strategy")
    b.p("The fact table was copied to a RANGE-partitioned table, fact_order_line_part, on year_month: "
        "13 monthly partitions (p201802 to p201902) plus p_future for later data. Because a column-store "
        "table in openGauss supports only LOCAL indexes ('Global partition index does not support column "
        "store'), the same four indexes are created as LOCAL indexes on every partition "
        "(sql/optimisation/03_create_partitioned_table.sql and 04_create_local_indexes.sql).")
    b.code("""CREATE TABLE fact_order_line_part (
    date_key INT NOT NULL, time_key SMALLINT NOT NULL, user_key INT NOT NULL,
    item_key INT NOT NULL, quantity INT NOT NULL, unit_price NUMERIC(10,2),
    gross_amount NUMERIC(14,2), year_month INT NOT NULL
) WITH (ORIENTATION = COLUMN)
PARTITION BY RANGE (year_month) (
    PARTITION p201802 VALUES LESS THAN (201803),
    ...                                        -- one partition per month
    PARTITION p201902 VALUES LESS THAN (201903),
    PARTITION p_future VALUES LESS THAN (MAXVALUE)
);
CREATE INDEX idx_part_year_month ON fact_order_line_part (year_month) LOCAL;""")

    b.h2("Measured results (median of 4 runs)")
    rows = _csv("task5_optimisation_times.csv")
    base = statistics.median([float(r["total_runtime_ms"]) for r in rows if r["stage"] == "baseline"])
    labels = [("baseline", "Baseline (no index, no partition)"),
              ("indexes_only", "Indexes only"),
              ("partitions_only", "Partitions only"),
              ("both", "Partitions + local indexes")]
    trows = []
    for key, label in labels:
        m = statistics.median([float(r["total_runtime_ms"]) for r in rows if r["stage"] == key])
        pct = (m / base - 1) * 100
        trows.append([label, f"{m:,.2f}", f"{pct:+.1f} %"])
    b.table(
        ["Optimisation stage", "Median time (ms)", "Change vs baseline"],
        trows, widths=[2.6, 1.5, 1.4], font=9.0,
        caption="Task 5 before/after table (task5_optimisation_times.csv)")
    b.fig(FIGS / "fig_bench_optimisation.png",
          "Task 5: median query time by optimisation stage, including the query_dop = 4 supplement",
          width=6.2)
    b.shot("S23_task5_explain_baseline.png", "EXPLAIN ANALYZE: baseline query on fact_order_line", width=6.2)
    b.shot("S24_task5_explain_indexes.png", "EXPLAIN ANALYZE: indexes only", width=6.2)
    b.shot("S25_task5_explain_partitions.png", "EXPLAIN ANALYZE: partitions only", width=6.2)
    b.shot("S26_task5_explain_both.png", "EXPLAIN ANALYZE: partitions + local indexes", width=6.2)

    b.h2("Why the improvement is under 40 % (required explanation)")
    b.p("None of the four stages reaches the 40 % target: indexes only is +3.3 %, partitions only is "
        "+10.6 %, and partitions with local indexes is +1.5 % against the baseline. The EXPLAIN ANALYZE "
        "plan shows that partition pruning works: the scan reports Iterations: 3 and Selected Partitions "
        "9..11, so only October, November and December 2018 are read. The fact-table scan itself costs "
        "only about 42 ms out of about 2,843 ms. The remaining time is spent in 'Vector Sort' and "
        "'Vector Sort Aggregate' because the query computes COUNT(DISTINCT f.user_key) over the "
        "surviving rows; sorting is needed to remove duplicate buyers. The B-tree indexes on date_key, "
        "year_month, user_key and item_key do not remove that sort, and on a column-store table a full "
        "column scan of three months is already cheap, so the index adds little.")
    b.p("A supplementary test (scripts/etl/06_bench_task5_dop.py) changes the execution resource: "
        "SET query_dop = 4 enables parallel execution. With four workers the same query takes 404.27 ms "
        "on the indexed fact table and 287.08 ms on the partitioned table with local indexes; that is "
        "85.8 % and 89.9 % below the baseline. The gain comes from parallel aggregation (the sort and "
        "aggregate run in parallel), not from the index alone. The admin default query_dop is 1.")
    b.table(
        ["Configuration (query_dop = 4)", "Median time (ms)", "Change vs baseline"],
        [["Indexed fact_order_line", "404.27", "-85.8 %"],
         ["Partitioned fact_order_line_part + local indexes", "287.08", "-89.9 %"]],
        widths=[2.9, 1.4, 1.3], font=9.0,
        caption="Task 5 supplement: parallel execution with SET query_dop = 4 (task5_dop_supplement.csv)")
    b.p("Recommendation: keep the monthly RANGE partitioning (it prunes correctly and costs nothing at "
        "query time), keep the indexes for selective point and date lookups, and use parallel execution "
        "(query_dop) for large analytical reports. Where the business needs a frequent distinct-buyer "
        "report, pre-aggregating or storing a buyer count per month/category, or rewriting the query to "
        "avoid COUNT(DISTINCT), would remove the sort bottleneck; that is the next optimisation to test.")


def task6(b):
    b.h1("Task 6: Vector Database & RAG [20 marks]")
    b.p("All Task 6 work runs in the same openGauss 7.0.0 database cit6234, with its built-in DataVec "
        "vector engine (VECTOR type, HNSW index) and its BM25 full-text index. Embeddings and generation "
        "use local Ollama models (all-minilm and deepseek-r1:1.5b); no external API is used.",
        italic=True)

    # 6.1
    b.h2("6.1 Scenario Selection and Justification [4 marks]")
    b.p("Scenario: semantic search and question answering over a knowledge base of Wikipedia articles. A "
        "user asks a natural-language question such as 'when is Halley's comet coming around again'; the "
        "system must find the passages that answer it and give a short answer with the source article. "
        "This is a realistic support/helpdesk or knowledge-management scenario, and it is the kind of "
        "task where keyword search alone is weak.")
    b.p("Why semantic search is needed and where BM25 is limited: BM25 ranks documents by the exact "
        "query terms (term frequency and inverse document frequency). It works well when the question "
        "uses the same words as the text, but it misses paraphrases and synonyms: a question about "
        "'who determines the size of the supreme court' has no term 'Congress added', and a question "
        "'where were the last 4 world cups held' matches the phrase but not the right article. An "
        "embedding maps questions and passages to vectors so that similar meaning gives a small distance "
        "even when the words differ. We still build a BM25 index on the same chunks, so the comparison in "
        "6.4 uses the same corpus and questions.")
    b.p("Dataset: Natural Questions (Google, used in the UDA retrieval subset, Hugging Face "
        "orgrctera/uda_nq_qa, 2,477 questions, Apache-2.0). Each question has a gold Wikipedia article "
        "(doc_url with the article revision id) and a short answer. The corpus is built from the source "
        "articles themselves: 645 distinct article titles. For each title the revision used by most "
        "questions was downloaded from the Wikipedia API (action=raw with oldid), cleaned of wiki markup, "
        "and stored with its title and revision id (data/raw/nq/nq_docs.jsonl).")

    # 6.2
    b.h2("6.2 openGauss Vector Database Setup and Embedding [6 marks]")
    b.rich([("Table (DataVec). ", {"bold": True}),
            ("CREATE TABLE rag_documents (chunk_id INT PRIMARY KEY, doc_id INT, title TEXT, chunk_no INT, "
             "content TEXT, embedding VECTOR(384)) stores one text chunk with its 384-dimensional "
             "embedding. The embedding model is all-minilm (SentenceTransformers MiniLM, 384 dims, "
             "run locally through Ollama 0.40.3). Articles are split on word boundaries into chunks of "
             "about 1,000 characters with 150-character overlap (scripts/rag/02_build_vector_table.py).", {})])
    b.code("""CREATE TABLE rag_documents (
    chunk_id  INT NOT NULL PRIMARY KEY,
    doc_id    INT NOT NULL,          -- Wikipedia revision id (oldid)
    title     TEXT,                  -- article title (gold document label)
    chunk_no  INT,
    content   TEXT,
    embedding VECTOR(384)
);""")
    b.rich([("Load and embedding. ", {"bold": True}),
            ("Each chunk is embedded with POST http://127.0.0.1:11434/api/embed "
             "(model all-minilm, batches of 64) and inserted with psycopg2 as a vector literal. "
             "Result: 645 articles -> 17,628 chunks in rag_documents; load and embedding time 126.6 s "
             "(evidence/rag/rag_setup_summary.json). The query 'SELECT COUNT(*) FROM rag_documents' "
             "returns 17,628.", {})])
    b.rich([("Indexes. ", {"bold": True}),
            ("An HNSW index on the embedding column and a BM25 index on content are created after the "
             "load (sql/vector_rag/02_rag_indexes.sql). Finding during the build: openGauss 7.0.0-RC3 "
             "(build 01b7e318) crashes the server (exit code 137) when an HNSW index is built with "
             "vector_cosine_ops, even on 10 rows. vector_l2_ops builds correctly at 384 dimensions, so "
             "the index uses L2 distance. all-minilm embeddings have unit length, so the L2 order and "
             "the cosine order of neighbours are the same; cosine similarity is still shown for "
             "readability (1 - cosine distance).", {})])
    b.code("""CREATE INDEX idx_rag_embedding_hnsw ON rag_documents
USING hnsw (embedding vector_l2_ops) WITH (m = 16, ef_construction = 64);

CREATE INDEX idx_rag_bm25 ON rag_documents USING bm25 (content);

-- vector query (uses the HNSW index: Ann Index Scan using idx_rag_embedding_hnsw)
SELECT title, chunk_no, 1 - (embedding <=> :q) AS cosine_sim
FROM rag_documents ORDER BY embedding <-> :q LIMIT 3;

-- BM25 query (needs the indexscan hint)
SELECT /*+ indexscan(rag_documents idx_rag_bm25) */ title, content <&> :q AS score
FROM rag_documents ORDER BY content <&> :q DESC LIMIT 10;""")
    b.shot("S28_task6_rag_indexes.png",
           "Vector table row count (17,628) and index list: HNSW (vector_l2_ops) and BM25", width=6.2)

    # 6.3
    b.h2("6.3 RAG Pipeline Implementation [6 marks]")
    b.p("Pipeline (scripts/rag/04_rag_demo.py): question -> embedding with all-minilm -> vector search "
        "for the top 3 chunks with the openGauss HNSW index -> prompt with the retrieved text as context "
        "-> local LLM (Ollama deepseek-r1:1.5b) -> answer. The same LLM is also asked the question "
        "without any context, so the effect of retrieval is visible. The diagram below shows the full "
        "architecture, including the corpus preparation and the separate BM25 path used only for the "
        "6.4 comparison.")
    b.fig_landscape(FIGS / "fig_rag_architecture.png",
          "Task 6 RAG architecture: corpus preparation, openGauss vector search (HNSW, L2 distance), "
          "BM25 comparison path and local Ollama LLM", width=6.5)
    b.code("""# retrieve top 3 chunks (openGauss DataVec HNSW index, L2)
cur.execute("SELECT title, chunk_no, 1 - (embedding <=> %s::vector) AS sim, content "
            "FROM rag_documents ORDER BY embedding <-> %s::vector LIMIT 3", (lit, lit))
context = "\\n\\n".join(f"[{t} | chunk {c} | cosine {float(s):.3f}]\\n{txt[:900]}"
                       for t, c, s, txt in hits)
prompt = ("Use only the context below to answer the question in one sentence. If the context does not "
          "contain the answer, say that you do not know.\\n\\nContext:\\n" + context +
          "\\n\\nQuestion: " + question + "\\nAnswer:")
# answer = POST http://127.0.0.1:11434/api/generate (model deepseek-r1:1.5b, stream=false)""")
    demo = json.loads((RAG / "rag_examples.json").read_text(encoding="utf-8"))

    def cut(s, n=230):
        s = " ".join((s or "").split())
        return s if len(s) <= n else s[: n - 1] + "..."

    rows = []
    for r in demo:
        src = ", ".join(f"{x['title']} (chunk {x['chunk_no']}, cos {x['cosine']:.3f})" for x in r["retrieved"])
        rows.append([r["question"], r["gold_answer"][:60], src, cut(r["answer_without_retrieval"]), cut(r["answer_with_rag"])])
    b.table(
        ["Question", "Gold answer (Natural Questions)", "Top retrieved chunks (article, chunk, cosine)",
         "LLM without retrieval", "LLM with openGauss RAG"],
        rows, widths=[1.05, 0.75, 1.35, 1.45, 1.6], font=7.0,
        caption="RAG demonstration: three real questions, with and without retrieval (evidence/rag/rag_examples.md)")
    b.p("Reading of the results: without retrieval the LLM invents (Halley's Comet 'in 2039', and it "
        "claims the size of the Supreme Court depends on the qualifications of the justices). With "
        "retrieval the Halley's Comet answer becomes correct ('mid-2061', period 74-79 years). The "
        "location question is answered correctly in both runs. For the Supreme Court size question the "
        "retrieved chunks (chunks 1, 11 and 0) do not contain the sentence 'Congress added justices', so "
        "the LLM correctly refuses to answer; this is a retrieval failure discussed in 6.4, not an LLM "
        "invention.")
    b.shot("S29_task6_rag_examples.png", "RAG answers with and without retrieval (evidence/rag/rag_examples.md)", width=6.2)

    # 6.4
    b.h2("6.4 Evaluation and Reflection [4 marks]")
    m = json.loads((RAG / "eval_metrics.json").read_text(encoding="utf-8"))
    b.rich([("Held-out set. ", {"bold": True}),
            ("From the 2,477 questions, 100 were sampled with a fixed seed (42) from the questions whose "
             "gold article is in the corpus; all 2,477 have their gold article in the corpus. A retrieved "
             "chunk is relevant when its article title equals the gold article title of the question. "
             "Metrics (scripts/rag/03_evaluate.py): Recall@5 = share of questions with at least one "
             "relevant chunk in the top 5; MRR = mean reciprocal rank of the first relevant chunk in the "
             "top 10; NDCG@10 = binary NDCG@10 divided by the ideal DCG, where the ideal list contains "
             "min(number of chunks of the gold article, 10) relevant chunks.", {})])
    b.table(
        ["Method", "Recall@5", "MRR", "NDCG@10", "Mean query time (ms)"],
        [["DataVec HNSW vector search (all-minilm 384-d)",
          f"{m['vector']['recall5']:.4f}", f"{m['vector']['mrr']:.4f}",
          f"{m['vector']['ndcg10']:.4f}", f"{m['vector']['ms']:.2f}"],
         ["BM25 full-text index (openGauss)",
          f"{m['bm25']['recall5']:.4f}", f"{m['bm25']['mrr']:.4f}",
          f"{m['bm25']['ndcg10']:.4f}", f"{m['bm25']['ms']:.2f}"]],
        widths=[2.4, 0.8, 0.8, 0.85, 1.35], font=8.5,
        caption="Task 6.4: retrieval quality on 100 held-out Natural Questions questions (evidence/rag/eval_metrics.json)")
    b.fig(FIGS / "fig_rag_metrics.png",
          "Task 6.4: Recall@5, MRR and NDCG@10 for vector search and BM25 on the same 100 questions",
          width=5.6)
    b.shot("S30_task6_eval_metrics.png",
           "Evaluation output: Recall@5, MRR and NDCG@10 for vector search and BM25", width=6.2)
    b.p("Comparison: vector search wins on all three quality measures - Recall@5 0.95 vs 0.93, MRR "
        "0.8903 vs 0.8004, NDCG@10 0.6658 vs 0.5544. The MRR gap is the largest: the vector index puts a "
        "gold-article chunk in the first position more often, while BM25 often finds the article lower in "
        "the list because the question words are spread over different sections. BM25 is faster (1.64 ms "
        "vs 3.51 ms per query) and it is exact for rare names; the vector time excludes the query "
        "embedding call. Both methods reach a high Recall@5 because the test questions and the gold "
        "articles share many content words; the vector advantage is larger where the wording differs.")
    b.rich([("Failure case. ", {"bold": True}),
            ("Vector search missed the gold article in the top 5 for 5 of the 100 questions. In 3 of "
             "those 5 BM25 did find it: 'where was the last world cup tournament held' and 'where were "
             "the last 4 world cups held' (gold article 'FIFA World Cup hosts') and 'who plays allison "
             "clark on grey's anatomy' (gold 'Liza Weil'). For the two World Cup questions the vector "
             "search returned '2002 FIFA World Cup' and 'England-Germany football rivalry' instead of the "
             "list article: the question asks about several tournaments over time, and chunks from a "
             "single tournament are closer in meaning to the question's surface topic. BM25 matched the "
             "exact words. The other two misses are 'who is the actor who plays david budd' (gold 'Richard "
             "Madden', top result 'David Bailie') and 'who played harry in the amazing spider man 2' (gold "
             "'Dane DeHaan', top result 'Spider-Man in film'): a person name shared by many actors and a "
             "film article with a list of cast members, where one 1,000-character chunk did not hold the "
             "answer sentence.", {})])
    b.p("Reflection and limits: (1) an RC3 build bug (HNSW with vector_cosine_ops crashes the server) "
        "forced the L2 operator class; the unit-length all-minilm vectors make this equivalent, but a "
        "different embedding model would need a normalisation step. (2) 1,000-character chunks with "
        "all-minilm's short context cut long articles into many chunks; the gold article is often in the "
        "top 10 but the answer sentence is in another chunk. A re-ranker or larger chunks with a "
        "longer-context embedding model would raise NDCG@10. (3) BM25 needs the indexscan hint in "
        "openGauss, otherwise the query fails with 'No BM25 index is used to the scan'. (4) the 1.5B "
        "generator is small: RAG fixes its wrong factual answers when the context holds the fact, and it "
        "refuses when the context does not - a safer behaviour than guessing.")


REFLECTIONS = [
    ("HADI ABDULLA", "242UC243PP",
     "I worked mainly on the data side of the project: I profiled the JD.com dataset, built the "
     "cleaning script, loaded the warehouse and checked the final numbers. The hardest decision "
     "was the basket. The source data has no order ID, so we had to decide whether one user at "
     "one timestamp is a real basket. I checked the rows and we agreed to use user plus timestamp. "
     "That choice changes every count in the fact table. Another difficult point was the 692 "
     "ordered items with no item_info record. We kept those rows and mapped them to an Unknown "
     "item instead of deleting real sales. If I did this work again without generative AI, I "
     "would write each cleaning rule myself first and test it on a small sample before the full "
     "load. The AI also made a real mistake here: it produced a PDF report with the table of "
     "contents printed twice because of a hidden template control. I noticed it during page "
     "checking and we fixed the builder so the contents appears once."),
    ("LEE XIN WEI", "251UC2517T",
     "My main part was the dimensional model. I helped define the grain of the fact table, the "
     "five dimensions, the surrogate keys and the date dimension with Chinese public holidays. "
     "The hardest design decision was the grain sentence. One row per order is wrong because "
     "there is no order ID, so we wrote one row per item bought by one user in one basket. I "
     "also had to decide whether category should be its own dimension or a column in the item "
     "dimension. We kept dim_category as a snowflake because category names repeat for "
     "thousands of items. Working on this taught me that a date table needs real holiday rules, "
     "not just weekends. Without generative AI I would draw the star schema by hand first and "
     "check each attribute against the source file before writing the DDL. The AI's first star "
     "schema and ERD drawings were not proper database diagrams, so we rebuilt them in draw.io "
     "with correct keys and crow's foot symbols."),
    ("TEOH XING RU", "263UC243Z9",
     "I worked mostly on Task 4, the SQL objects: the stored procedure, the trigger, the "
     "function, the complex query, the ROLLUP query, the view and the window functions, and I "
     "helped run the row, column and MOT timing tests. The hardest part was the trigger. I had "
     "to show the table before a bad insert, after the log row was written and after a rejected "
     "row with quantity 600 was rolled back, so the business rule was visible in the output. "
     "The ROLLUP query was also tricky because the subtotal rows show NULL, and we used "
     "COALESCE to give them readable labels. I learned that openGauss storage engines behave "
     "differently: MOT is fast for small lookups but not for large joins, and it rejected our "
     "NUMERIC totals. That was a real AI mistake. The AI wrote NUMERIC aggregate columns for "
     "the MOT table, the query failed, and we changed the copy to DOUBLE PRECISION after "
     "testing. Without AI I would read the engine limits before writing the benchmark DDL."),
    ("TOH SHI JUN", "252UC254RW",
     "I concentrated on Task 5 and Task 6. For Task 5 I ran the baseline, indexes only, "
     "partitions only and both together, and checked the EXPLAIN ANALYZE plans. For Task 6 I "
     "helped load the Natural Questions chunks, built the vector indexes and worked on the "
     "retrieval evaluation. The hardest decision was the distance metric. We planned to use "
     "cosine distance, but the openGauss build crashed when the HNSW index used cosine, so we "
     "switched to L2 after checking that the all-minilm vectors have unit length, which makes "
     "the order of neighbours the same. Task 5 was also hard because the indexes did not speed "
     "up the query until we understood that COUNT DISTINCT sorting was the bottleneck; setting "
     "query_dop to 4 cut the time by about 90 percent. Without generative AI I would run the "
     "benchmarks on one query at a time and record the plans myself. The AI suggested the "
     "cosine index from the documentation without knowing it would crash, and we had to find "
     "and correct that error through repeated tests."),
]


def task7(b):
    b.h1("Task 7: Documentation and Presentation [3 marks]")
    b.h2("7.1 Final Report Check [1 mark]")
    b.table(
        ["Rubric item", "Where it is answered in this report", "Evidence"],
        [["1.1 Case study selection", "Section 1.1", "S01, S02, dataset citation"],
         ["1.2 Business processes", "Section 1.2", "process table"],
         ["1.3 ERD / 3NF + design change", "Section 1.3", "S03 hand-drawn photo, ERD figure, star schema figure"],
         ["2.1 Process selection", "Section 2.1", "text"],
         ["2.2 Grain + worksheet", "Section 2.2", "S04 handwritten worksheet, grain row-count table"],
         ["2.3 Date dimension + 3 dimensions", "Section 2.3", "S05 (31 holidays), S06, day-type table, dimension table"],
         ["2.4 Facts", "Section 2.4", "facts table"],
         ["2.5 Column-store DDL", "Section 2.5", "S07 gsql table description output"],
         ["3.1 Data sources + ETL flow", "Section 3.1", "source table, ETL flow diagram"],
         ["3.2 Data quality issue", "Section 3.2", "S08, S09, S10 + code + rules table"],
         ["3.3 ETL pipeline + verification", "Section 3.3", "S11"],
         ["4.1-4.7 SQL objects", "Sections 4.1-4.7", "SQL + output table + S12-S18"],
         ["4.8 Row vs column vs MOT", "Section 4.8", "S19-S22, timing table, benchmark figure"],
         ["5 Optimisation", "Section 5", "S23-S27, two timing tables, optimisation figure"],
         ["6.1 Scenario", "Section 6.1", "text"],
         ["6.2 Vector setup", "Section 6.2", "S28, load script, architecture figure"],
         ["6.3 RAG pipeline", "Section 6.3", "S29, rag_examples.md"],
         ["6.4 Evaluation + reflection", "Section 6.4", "S30, eval_metrics.json, metrics figure"],
         ["7.2 Individual reflections", "Section 7.2", "signed text"]],
        widths=[1.7, 2.5, 1.9], font=7.8,
        caption="Rubric coverage map of this report")

    b.h2("7.2 Individual Reflections [2 marks]")
    b.p("Each member wrote the reflection below from their own work in this project. The four "
        "reflections are different in content and wording.", italic=True)
    for i, (name, sid, text) in enumerate(REFLECTIONS, 1):
        b.h3(f"Member {i}: {name} ({sid})")
        b.p(text)
        b.p(f"(Word count: {len(text.split())} words)", italic=True, size=9)
    b.p("Signed contribution statement: see Appendix A. Meeting records: see Appendix B. "
        "Git commit history: see Appendix C.")


def references(b):
    b.h1("References")
    refs = [
        "Chen, L., Zhang, H., Xiao, J., He, C., and Zhang, C. (2019) 'HGAT: Hierarchical Graph Attention "
        "Network for Fake News Detection', Proceedings of the 28th International Joint Conference on "
        "Artificial Intelligence (IJCAI 2019), pp. 2140-2146. https://www.ijcai.org/proceedings/2019/293",
        "JD Data Science Lab. JD.com user behaviour dataset (IJCAI 2019). GitHub repository: "
        "https://github.com/guyulongcs/IJCAI2019_HGAT (research purpose only; accessed 24 December 2026).",
        "Kwiatkowski, T. et al. (2019) 'Natural Questions: A Benchmark for Question Answering Research', "
        "Transactions of the Association for Computational Linguistics, 7, pp. 452-466.",
        "Hugging Face. UDA Natural Questions (Retrieval) dataset, orgrctera/uda_nq_qa, Apache-2.0. "
        "https://huggingface.co/datasets/orgrctera/uda_nq_qa (accessed 24 December 2026).",
        "openGauss (2026) openGauss Documentation: DataVec vector database, BM25 index, MOT and "
        "column-store tables. https://docs.opengauss.org/",
        "Reimers, N. and Gurevych, I. (2019) 'Sentence-BERT: Sentence Embeddings using Siamese "
        "BERT-Networks'. all-minilm model: https://ollama.com/library/all-minilm",
        "State Council of the People's Republic of China (2017, 2018) Public holiday arrangement notices "
        "for 2018 and 2019 (国务院办公厅关于2018年/2019年部分节假日安排的通知).",
    ]
    for i, r in enumerate(refs, 1):
        b.p(f"[{i}] {r}", size=10)


def appendices(b):
    b.h1("Appendices")
    b.h2("Appendix A: Signed Contribution Statement")
    b.p("We confirm that the work in this report is our own group work and that each member contributed "
        "as described below.")
    b.table(
        ["Student name", "Student ID", "Main contribution", "Signature", "Date"],
        [["HADI ABDULLA", "242UC243PP",
          "Project coordination; dataset profiling; cleaning and ETL pipeline; verification; report assembly", "", ""],
         ["LEE XIN WEI", "251UC2517T",
          "Dimensional model (star schema, grain worksheet); date dimension and China public holidays; surrogate keys", "", ""],
         ["TEOH XING RU", "263UC243Z9",
          "SQL objects (procedure, trigger, function, view); complex queries and window functions; row/column/MOT benchmark", "", ""],
         ["TOH SHI JUN", "252UC254RW",
          "Performance optimisation tests (indexes, partitions); vector/RAG pipeline; retrieval evaluation", "", ""]],
        widths=[1.15, 0.9, 2.25, 1.0, 0.7], font=8.0,
        caption="Contribution statement (signature and date are added by hand before submission)")
    b.shot("S31_appendix_a_signed_statement.jpg",
           "Signed contribution statement from all four members (photo/scan)", width=5.8)
    b.h2("Appendix B: Meeting Logs / Group Discussion Evidence")
    b.p("The group's meeting record is kept in docs/MEETING_LOG.md in the project repository. "
        "Genuine photos or screenshots of the group discussion are attached here before submission.")
    b.h2("Appendix C: Git Commit Records / File History")
    import subprocess
    commits = []
    try:
        out = subprocess.run(["git", "-C", str(ROOT), "log", "--reverse",
                              "--pretty=format:%h|%ad|%an|%s", "--date=short"],
                             capture_output=True, text=True, timeout=10)
        for line in out.stdout.strip().splitlines():
            parts = line.split("|", 3)
            if len(parts) == 4:
                commits.append(parts)
    except Exception:
        commits = []
    if commits:
        b.p("The project history is in the GitHub repository "
            "https://github.com/Matrified/Advanced-Database-G2. The commits created for this "
            "submission are listed below.")
        b.table(["Commit", "Date", "Author", "Message"],
                [[c[0], c[1], c[2], c[3]] for c in commits],
                widths=[0.75, 0.85, 1.45, 3.0], font=7.6,
                caption="Git commit history of the project repository")
    else:
        b.p("The project repository is https://github.com/Matrified/Advanced-Database-G2. "
            "The commit history is recorded in docs/GIT_EVIDENCE_GUIDE.md.")
