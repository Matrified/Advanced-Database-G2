"""Task 6.2: chunk the NQ documents, embed them with Ollama all-minilm, load into openGauss.

Steps
  1. read data/raw/nq/nq_docs.jsonl (645 Wikipedia articles, saved revisions)
  2. split each article into ~1000-character chunks with 150-character overlap
  3. embed every chunk with Ollama /api/embed (model all-minilm, 384 dimensions)
  4. insert into rag_documents (vector column) in batches
  5. create the HNSW index and the BM25 index
The database password is read from the container environment (not stored in this repo).
"""
import json
import subprocess
import time
import urllib.request
from pathlib import Path

import psycopg2
from psycopg2.extras import execute_values

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "data" / "raw" / "nq" / "nq_docs.jsonl"
OUT = ROOT / "evidence" / "rag"
OUT.mkdir(parents=True, exist_ok=True)
LOGS = ROOT / "logs"

EMBED_MODEL = "all-minilm"
CHUNK_CHARS = 1000
OVERLAP = 150
MIN_CHUNK = 200
BATCH = 64


def db_password():
    """Password of the project user 'student' (kept out of the repository)."""
    import os
    pw = os.environ.get("CIT_DB_PASSWORD")
    if not pw:
        raise RuntimeError("Set CIT_DB_PASSWORD to the password of database user student")
    return pw


def embed(texts):
    req = urllib.request.Request(
        "http://127.0.0.1:11434/api/embed",
        data=json.dumps({"model": EMBED_MODEL, "input": texts}).encode(),
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())["embeddings"]


def chunk_text(text):
    """Split on word boundaries into chunks of about CHUNK_CHARS characters."""
    words = text.split()
    chunks, cur, cur_len = [], [], 0
    for w in words:
        cur.append(w)
        cur_len += len(w) + 1
        if cur_len >= CHUNK_CHARS:
            chunks.append(" ".join(cur))
            # keep an overlap tail
            tail, tlen = [], 0
            for tw in reversed(cur):
                tail.insert(0, tw)
                tlen += len(tw) + 1
                if tlen >= OVERLAP:
                    break
            cur, cur_len = tail, tlen
    if cur and cur_len >= MIN_CHUNK:
        chunks.append(" ".join(cur))
    return chunks


def main():
    docs = [json.loads(l) for l in open(DOCS, encoding="utf-8")]
    print("documents:", len(docs))

    rows = []          # (chunk_id, doc_id, title, chunk_no, content)
    cid = 0
    for d in docs:
        title = d["title"].replace("_", " ")
        oldid = int(d["oldid"]) if d.get("oldid") else 0
        chunks = chunk_text(d["text"])
        for j, ch in enumerate(chunks):
            rows.append((cid, oldid, title, j, ch))
            cid += 1
    print("chunks:", len(rows))

    conn = psycopg2.connect(host="127.0.0.1", port=5432, dbname="cit6234",
                            user="student", password=db_password())
    conn.autocommit = False
    cur = conn.cursor()
    cur.execute("TRUNCATE rag_documents")
    conn.commit()

    t0 = time.time()
    inserted = 0
    for i in range(0, len(rows), BATCH):
        batch = rows[i:i + BATCH]
        embs = embed([b[4] for b in batch])
        values = [(b[0], b[1], b[2], b[3], b[4],
                   "[" + ",".join(f"{x:.6f}" for x in e) + "]")
                  for b, e in zip(batch, embs)]
        execute_values(
            cur,
            "INSERT INTO rag_documents (chunk_id, doc_id, title, chunk_no, content, embedding) VALUES %s",
            values, template="(%s, %s, %s, %s, %s, %s::vector)")
        conn.commit()
        inserted += len(batch)
        if inserted % 2048 < BATCH:
            print(f"inserted {inserted}/{len(rows)}  ({time.time() - t0:.0f}s)", flush=True)
    print("inserted total:", inserted, "seconds:", round(time.time() - t0, 1))

    cur.execute("SELECT COUNT(*), COUNT(DISTINCT title), COUNT(DISTINCT doc_id) FROM rag_documents")
    print("db count, titles, docs:", cur.fetchone())

    # indexes (after load)
    cur.execute("CREATE INDEX idx_rag_embedding_hnsw ON rag_documents USING hnsw (embedding vector_l2_ops) WITH (m = 16, ef_construction = 64)")
    conn.commit()
    print("HNSW index created")
    cur.execute("CREATE INDEX idx_rag_bm25 ON rag_documents USING bm25 (content)")
    conn.commit()
    print("BM25 index created")
    cur.execute("SELECT indexname, indexdef FROM pg_indexes WHERE tablename='rag_documents' ORDER BY indexname")
    for r in cur.fetchall():
        print(r[0], "|", r[1][:110])
    cur.execute("SELECT COUNT(*) FROM rag_documents")
    summary = {"documents": len(docs), "chunks": inserted, "embedding_model": EMBED_MODEL,
               "embedding_dim": 384, "index": "HNSW m=16 ef_construction=64 L2 (vector_l2_ops); BM25 on content",
               "load_seconds": round(time.time() - t0, 1)}
    (OUT / "rag_setup_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    conn.close()


if __name__ == "__main__":
    main()
