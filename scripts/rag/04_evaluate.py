"""Task 6.4: compare vector search with BM25 full-text search on 100 questions.

A passage counts as right when it comes from the article that Natural Questions names
as the source. The 100 questions are drawn with a fixed seed, so every run uses the same ones.

  Recall@5  share of questions with a right passage in the first 5 results
  MRR       average of 1 / position of the first right passage (0 if not in the first 10)
  NDCG@10   how close the first 10 results are to the best possible order (1 = perfect)
"""
import csv
import html
import json
import math
import random
import re
import statistics
import urllib.parse
from pathlib import Path

from common import embed, quote, run_sql, to_vector

ROOT = Path(__file__).resolve().parents[2]

passages = {}
for line in run_sql("SELECT title, COUNT(*) FROM rag_documents GROUP BY title;"):
    title, count = line.split("\t")
    passages[title] = int(count)

questions = []
for line in open(ROOT / "data/raw/nq/nq_qa.jsonl", encoding="utf-8"):
    row = json.loads(line)
    address = urllib.parse.urlparse(html.unescape(row["doc_url"]))
    title = urllib.parse.parse_qs(address.query)["title"][0].replace("_", " ")
    if title in passages:
        questions.append((row["input"], title))
questions = sorted(random.Random(42).sample(questions, 100))

sql = ["\\timing on"]
for text, _ in questions:
    vector = to_vector(embed([text])[0])
    sql.append("\\echo #vector")
    sql.append(f"SELECT title FROM rag_documents ORDER BY embedding <-> '{vector}' LIMIT 10;")
    sql.append("\\echo #bm25")
    sql.append("SELECT /*+ indexscan(rag_documents idx_rag_bm25) */ title FROM rag_documents "
               f"ORDER BY content <&> {quote(text)} DESC LIMIT 10;")

results = []
for line in run_sql("\n".join(sql)):
    if line.startswith("#"):
        results.append({"method": line[1:], "titles": [], "ms": 0.0})
    elif results and re.match(r"Time: [\d.]+ ms", line):
        results[-1]["ms"] = float(line.split()[1])
    elif results:
        results[-1]["titles"].append(line)


def score(titles, right):
    hit = [title == right for title in titles]
    first = hit.index(True) + 1 if True in hit else None
    gain = sum(1 / math.log2(i + 2) for i, h in enumerate(hit) if h)
    best = sum(1 / math.log2(i + 2) for i in range(min(passages[right], 10)))
    return first, float(first is not None and first <= 5), 1 / first if first else 0.0, gain / best


table = []
for n, (text, right) in enumerate(questions):
    for result in results[2 * n:2 * n + 2]:
        table.append([text, right, result["method"], result["titles"][0], *score(result["titles"], right), result["ms"]])

with open(ROOT / "logs/rag_evaluation.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["question", "right_article", "method", "first_result", "first_right_position",
                "recall5", "mrr", "ndcg10", "ms"])
    w.writerows(table)

print(f"{'method':8}{'Recall@5':>10}{'MRR':>8}{'NDCG@10':>10}{'median ms':>11}")
for method in ("vector", "bm25"):
    part = [r for r in table if r[2] == method]
    print(f"{method:8}{statistics.mean(r[5] for r in part):>10.2f}{statistics.mean(r[6] for r in part):>8.2f}"
          f"{statistics.mean(r[7] for r in part):>10.2f}{statistics.median(r[8] for r in part):>11.1f}")
