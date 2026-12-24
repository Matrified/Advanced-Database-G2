"""Task 6.4: retrieval evaluation on a held-out set of Natural Questions.

Methods compared on the same corpus (chunks of 645 Wikipedia articles in openGauss):
  1. Vector retrieval  : DataVec HNSW index, cosine distance (operator <=>)
  2. BM25 full-text    : openGauss BM25 index, score operator <&>
Metric: a chunk is relevant when its article title equals the gold Wikipedia title of
the question (Natural Questions gives the source article for every question).
  Recall@5  : at least one relevant chunk in the top 5
  MRR       : 1 / rank of the first relevant chunk (top 10); 0 if none
  NDCG@10   : DCG with binary relevance / ideal DCG (=1)
Held-out set: 100 questions sampled with a fixed seed from the questions whose gold
article is in the corpus. Results: evidence/rag/eval_metrics.json and eval_questions.csv.
"""
import csv
import html
import json
import math
import random
import subprocess
import time
import urllib.parse
import urllib.request
from pathlib import Path

import psycopg2

ROOT = Path(__file__).resolve().parents[2]
QA = ROOT / "data" / "raw" / "nq" / "nq_qa.jsonl"
OUT = ROOT / "evidence" / "rag"
OUT.mkdir(parents=True, exist_ok=True)
EMBED_MODEL = "all-minilm"
TOP_K = 10
N_QUESTIONS = 100
SEED = 42


def db_password():
    """Password of the project user 'student' (kept out of the repository)."""
    import os
    pw = os.environ.get("CIT_DB_PASSWORD")
    if not pw:
        raise RuntimeError("Set CIT_DB_PASSWORD to the password of database user student")
    return pw


def embed_one(text):
    req = urllib.request.Request(
        "http://127.0.0.1:11434/api/embed",
        data=json.dumps({"model": EMBED_MODEL, "input": text}).encode(),
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())["embeddings"][0]


def vec_literal(e):
    return "[" + ",".join(f"{x:.6f}" for x in e) + "]"


def load_questions(cur):
    cur.execute("SELECT DISTINCT title FROM rag_documents")
    titles = {r[0] for r in cur.fetchall()}
    qs = []
    with open(QA, encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            u = html.unescape(r["doc_url"])
            t = urllib.parse.parse_qs(urllib.parse.urlparse(u).query).get("title", [""])[0]
            t = t.replace("_", " ")
            if t in titles:
                try:
                    ans = json.loads(r["answers"])
                    short = ans.get("short_answer") or ans.get("long_answer") or ""
                except Exception:  # noqa: BLE001
                    short = ""
                qs.append({"question": r["input"], "gold_title": t, "gold_answer": short})
    print("questions with gold article in corpus:", len(qs), "of 2477")
    rnd = random.Random(SEED)
    return sorted(rnd.sample(qs, min(N_QUESTIONS, len(qs))), key=lambda x: x["question"])


def metrics(titles, gold, nrel):
    """Binary relevance: a chunk is relevant when its article title is the gold title.
    NDCG@10 = DCG@10 / IDCG@10, where the ideal list contains min(nrel, 10) relevant chunks."""
    rel = [1 if t == gold else 0 for t in titles[:TOP_K]]
    recall5 = 1 if any(rel[:5]) else 0
    mrr = 0.0
    for i, r in enumerate(rel, start=1):
        if r:
            mrr = 1.0 / i
            break
    dcg = sum(r / math.log2(i + 2) for i, r in enumerate(rel))
    idcg = sum(1.0 / math.log2(i + 2) for i in range(min(nrel, TOP_K)))
    return recall5, mrr, (dcg / idcg if idcg > 0 else 0.0)


def search_vector(cur, q, lit):
    cur.execute(
        "SELECT title, chunk_no, 1 - (embedding <=> %s::vector) AS cosine_sim "
        "FROM rag_documents ORDER BY embedding <-> %s::vector LIMIT %s",
        (lit, lit, TOP_K))
    return [(r[0], r[1], float(r[2])) for r in cur.fetchall()]


def search_bm25(cur, q):
    cur.execute(
        "SELECT /*+ indexscan(rag_documents idx_rag_bm25) */ title, chunk_no, content <&> %s AS score "
        "FROM rag_documents ORDER BY content <&> %s DESC LIMIT %s",
        (q, q, TOP_K))
    return [(r[0], r[1], float(r[2])) for r in cur.fetchall()]


def main():
    conn = psycopg2.connect(host="127.0.0.1", port=5432, dbname="cit6234",
                            user="student", password=db_password())
    cur = conn.cursor()
    qs = load_questions(cur)
    cur.execute("SELECT title, COUNT(*) FROM rag_documents GROUP BY title")
    n_chunks = {r[0]: int(r[1]) for r in cur.fetchall()}
    for q in qs:
        q["n_rel"] = n_chunks.get(q["gold_title"], 1)

    # Confirm that the vector query uses the HNSW index
    lit0 = vec_literal(embed_one(qs[0]["question"]))
    cur.execute("EXPLAIN SELECT title FROM rag_documents ORDER BY embedding <-> %s::vector LIMIT 10", (lit0,))
    plan = "\n".join(r[0] for r in cur.fetchall())
    (OUT / "vector_plan.txt").write_text(plan, encoding="utf-8")
    print("vector plan uses HNSW:", "idx_rag_embedding_hnsw" in plan or "HNSW" in plan.upper())

    rows = []
    agg = {"vector": {"recall5": [], "mrr": [], "ndcg10": [], "ms": []},
           "bm25": {"recall5": [], "mrr": [], "ndcg10": [], "ms": []}}
    for i, q in enumerate(qs, start=1):
        lit = vec_literal(embed_one(q["question"]))
        t0 = time.perf_counter()
        v = search_vector(cur, q["question"], lit)
        agg["vector"]["ms"].append((time.perf_counter() - t0) * 1000)
        t0 = time.perf_counter()
        b = search_bm25(cur, q["question"])
        agg["bm25"]["ms"].append((time.perf_counter() - t0) * 1000)
        vr, vm, vn = metrics([x[0] for x in v], q["gold_title"], q["n_rel"])
        br, bm, bn = metrics([x[0] for x in b], q["gold_title"], q["n_rel"])
        for key, (r, m, n) in (("vector", (vr, vm, vn)), ("bm25", (br, bm, bn))):
            agg[key]["recall5"].append(r)
            agg[key]["mrr"].append(m)
            agg[key]["ndcg10"].append(n)
        rows.append({
            "question": q["question"], "gold_title": q["gold_title"], "gold_answer": q["gold_answer"][:120],
            "vector_top1_title": v[0][0] if v else "", "vector_top1_sim": round(v[0][2], 4) if v else "",
            "vector_recall5": vr, "vector_mrr": round(vm, 4), "vector_ndcg10": round(vn, 4),
            "bm25_top1_title": b[0][0] if b else "", "bm25_top1_score": round(b[0][2], 4) if b else "",
            "bm25_recall5": br, "bm25_mrr": round(bm, 4), "bm25_ndcg10": round(bn, 4),
        })
        if i % 20 == 0:
            print("evaluated", i, flush=True)

    def mean(x):
        return round(sum(x) / len(x), 4) if x else 0.0

    summary = {
        "questions_evaluated": len(qs), "seed": SEED, "top_k": TOP_K,
        "corpus_documents": 645,
        "vector": {k: mean(v) if k != "ms" else round(sum(v) / len(v), 2) for k, v in agg["vector"].items()},
        "bm25": {k: mean(v) if k != "ms" else round(sum(v) / len(v), 2) for k, v in agg["bm25"].items()},
        "metric_defs": {"recall5": "share of questions with a gold-title chunk in top 5",
                        "mrr": "mean reciprocal rank of the first gold-title chunk (top 10)",
                        "ndcg10": "binary NDCG@10 divided by the ideal DCG (ideal list = min(gold-article chunks, 10) relevant chunks)",
                        "ms": "mean query time in milliseconds (embedding excluded for vector)"},
    }
    (OUT / "eval_metrics.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    with open(OUT / "eval_questions.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(json.dumps(summary, indent=2))

    # failure examples for the report: vector missed, BM25 maybe found it
    fails = [r for r in rows if r["vector_recall5"] == 0]
    print("vector Recall@5 misses:", len(fails))
    for r in fails[:5]:
        print("MISS:", r["question"], "| gold:", r["gold_title"], "| vector top1:", r["vector_top1_title"],
              "| bm25 recall5:", r["bm25_recall5"])
    conn.close()


if __name__ == "__main__":
    main()
