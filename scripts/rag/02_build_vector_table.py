"""Task 6.2: articles -> passages -> embeddings -> openGauss.

Run sql/vector_rag/01_rag_ddl.sql before this script and 02_rag_indexes.sql after it.
"""
import csv
import io
import json
import math
from pathlib import Path

from common import embed, run_sql, to_vector

DOCS = Path(__file__).resolve().parents[2] / "data/raw/nq/nq_docs.jsonl"
PASSAGE = 1000    # characters in one passage
OVERLAP = 150     # characters repeated at the start of the next passage
SHORTEST = 200    # a last piece shorter than this is dropped


def split(text):
    """Cut a text into passages without breaking a word."""
    passages, words, length = [], [], 0
    for word in text.split():
        words.append(word)
        length += len(word) + 1
        if length >= PASSAGE:
            passages.append(" ".join(words))
            tail, length = [], 0
            while length < OVERLAP:
                tail.insert(0, words.pop())
                length += len(tail[0]) + 1
            words = tail
    if words and length >= SHORTEST:
        passages.append(" ".join(words))
    return passages


rows = []
articles = [json.loads(line) for line in open(DOCS, encoding="utf-8")]
for article in articles:
    for number, passage in enumerate(split(article["text"])):
        rows.append([len(rows), int(article["oldid"]), article["title"].replace("_", " "), number, passage])
print("articles:", len(articles), " passages:", len(rows))

shortest = longest = 1.0
for start in range(0, len(rows), 64):
    batch = rows[start:start + 64]
    for row, numbers in zip(batch, embed([r[4] for r in batch])):
        size = math.sqrt(sum(x * x for x in numbers))
        shortest, longest = min(shortest, size), max(longest, size)
        row.append(to_vector(numbers))
print(f"embedding length: {shortest:.4f} to {longest:.4f}")

for start in range(0, len(rows), 2000):
    data = io.StringIO()
    csv.writer(data, lineterminator="\n").writerows(rows[start:start + 2000])
    run_sql("COPY rag_documents FROM STDIN WITH (FORMAT csv);\n" + data.getvalue() + "\\.\n")
print("rows in openGauss:", run_sql("SELECT COUNT(*) FROM rag_documents;")[0])
