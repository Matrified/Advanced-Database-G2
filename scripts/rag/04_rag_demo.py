"""Task 6.3: RAG demonstration. Three real Natural Questions questions.

For each question:
  * retrieve the top 3 chunks from openGauss (DataVec cosine search)
  * ask the local LLM (Ollama deepseek-r1:1.5b) to answer WITHOUT context
  * ask the same LLM to answer WITH the retrieved context
  * save both answers, the gold answer and the retrieved article titles to evidence/rag/
"""
import html
import json
import re
import subprocess
import urllib.parse
import urllib.request
from pathlib import Path

import psycopg2

ROOT = Path(__file__).resolve().parents[2]
QA = ROOT / "data" / "raw" / "nq" / "nq_qa.jsonl"
OUT = ROOT / "evidence" / "rag"
OUT.mkdir(parents=True, exist_ok=True)
EMBED_MODEL = "all-minilm"
LLM_MODEL = "deepseek-r1:1.5b"

QUESTIONS = [
    "who determines the size of the supreme court",
    "where is the supreme court of the united states located",
    "when is halley's comet coming around again",
]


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


def llm(prompt, max_tokens=1400):
    payload = {"model": LLM_MODEL, "prompt": prompt, "stream": False,
               "options": {"temperature": 0, "num_predict": max_tokens}}
    req = urllib.request.Request(
        "http://127.0.0.1:11434/api/generate",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        data = json.loads(r.read())
    out = data.get("response") or ""
    if not out.strip() and data.get("thinking"):
        out = re.sub(r"<think>.*?</think>", "", data["thinking"], flags=re.S)
    return out.strip()


def main():
    conn = psycopg2.connect(host="127.0.0.1", port=5432, dbname="cit6234",
                            user="student", password=db_password())
    cur = conn.cursor()

    # gold answers from the QA file
    gold = {}
    with open(QA, encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            q = r["input"].strip().lower()
            if q in [x.lower() for x in QUESTIONS]:
                try:
                    a = json.loads(r["answers"])
                    gold[q] = (a.get("short_answer") or a.get("long_answer") or "")[:200]
                except Exception:  # noqa: BLE001
                    gold[q] = ""

    md = ["# Task 6.3 RAG demonstration\n",
          f"Models: embedding `{EMBED_MODEL}` (384-d), generator `{LLM_MODEL}` via Ollama. "
          "Retrieval: openGauss DataVec HNSW index (L2, equivalent to cosine for unit-length embeddings), top 3 chunks; cosine similarity is shown.\n"]
    records = []
    for q in QUESTIONS:
        lit = "[" + ",".join(f"{x:.6f}" for x in embed_one(q)) + "]"
        cur.execute(
            "SELECT title, chunk_no, 1 - (embedding <=> %s::vector) AS sim, content "
            "FROM rag_documents ORDER BY embedding <-> %s::vector LIMIT 3", (lit, lit))
        hits = cur.fetchall()
        context = "\n\n".join(f"[{t} | chunk {c} | cosine {float(s):.3f}]\n{txt[:900]}"
                              for t, c, s, txt in hits)
        prompt_no = f"Question: {q}\nAnswer in one sentence."
        prompt_rag = ("Use only the context below to answer the question in one sentence. "
                      "If the context does not contain the answer, say that you do not know.\n\n"
                      f"Context:\n{context}\n\nQuestion: {q}\nAnswer:")
        ans_no = llm(prompt_no)
        ans_rag = llm(prompt_rag)
        g = gold.get(q.lower(), "")
        rec = {"question": q, "gold_answer": g,
               "retrieved": [{"title": t, "chunk_no": c, "cosine": round(float(s), 4)} for t, c, s, _ in hits],
               "answer_without_retrieval": ans_no, "answer_with_rag": ans_rag}
        records.append(rec)
        md.append(f"\n## Question: {q}\n")
        md.append(f"**Gold answer (Natural Questions):** {g}\n")
        md.append("**Retrieved chunks:** " + ", ".join(f"{t} (chunk {c}, cosine {float(s):.3f})" for t, c, s, _ in hits) + "\n")
        md.append(f"**LLM without retrieval:** {ans_no}\n")
        md.append(f"**LLM with openGauss RAG:** {ans_rag}\n")
        print("done:", q, flush=True)

    (OUT / "rag_examples.md").write_text("\n".join(md), encoding="utf-8")
    (OUT / "rag_examples.json").write_text(json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8")
    print("saved", OUT / "rag_examples.md")
    conn.close()


if __name__ == "__main__":
    main()
