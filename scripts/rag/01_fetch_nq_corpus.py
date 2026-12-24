"""Task 6 data: download the UDA Natural Questions QA pairs and their source documents.

Source of QA: Hugging Face dataset orgrctera/uda_nq_qa (2,477 rows, Apache-2.0),
read through the Hugging Face datasets-server JSON API (no pandas/pyarrow needed).
Source of documents: the exact Wikipedia revision inside each doc_url
(en.wikipedia.org action=raw with oldid), so the corpus is the same text the
Natural Questions annotators read.

Outputs:
  data/raw/nq/nq_qa.jsonl   one question per line
  data/raw/nq/nq_docs.jsonl one Wikipedia article per line (title, oldid, url, text)
"""
import html
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "raw" / "nq"
OUT.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "CIT6234-Student-Project/1.0 (academic data warehouse assignment)"}


def get_json(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


# ---------- 1. QA pairs ----------
qa_file = OUT / "nq_qa.jsonl"
if not qa_file.exists():
    rows = []
    offset = 0
    while True:
        url = ("https://datasets-server.huggingface.co/rows?dataset=orgrctera%2Fuda_nq_qa"
               f"&config=default&split=default&offset={offset}&length=100")
        data = get_json(url)
        batch = data.get("rows", [])
        if not batch:
            break
        for item in batch:
            r = item["row"]
            rows.append(r)
        offset += len(batch)
        print("qa rows:", offset, flush=True)
        if offset >= data.get("num_rows_total", 0):
            break
    with open(qa_file, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("QA pairs saved:", sum(1 for _ in open(qa_file, encoding="utf-8")))

# ---------- 2. unique documents (one revision per article title) ----------
# doc_url contains the Wikipedia oldid, so the 2,477 questions point to 1,743
# different revisions of only 645 articles. We fetch one revision per article:
# the revision that most questions use.
from collections import Counter, defaultdict  # noqa: E402

rev_counter = defaultdict(Counter)
with open(qa_file, encoding="utf-8") as f:
    for line in f:
        r = json.loads(line)
        u = html.unescape(r["doc_url"])
        qs = urllib.parse.parse_qs(urllib.parse.urlparse(u).query)
        title = qs.get("title", [""])[0]
        oldid = qs.get("oldid", [""])[0]
        rev_counter[title][oldid] += 1

docs = {}
for title, cnt in rev_counter.items():
    oldid = cnt.most_common(1)[0][0]
    docs[title] = f"https://en.wikipedia.org/w/index.php?title={urllib.parse.quote(title)}&oldid={oldid}"
print("unique doc_url:", 1743, "unique article titles:", len(docs))


def clean_wiki(text):
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    text = re.sub(r"<ref[^>]*/>", " ", text)
    text = re.sub(r"<ref.*?</ref>", " ", text, flags=re.S)
    for _ in range(6):  # nested templates
        new = re.sub(r"\{\{[^{}]*\}\}", " ", text)
        if new == text:
            break
        text = new
    text = re.sub(r"\[\[(?:File|Image|Category):[^\]]*\]\]", " ", text, flags=re.I)
    text = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", text)
    text = re.sub(r"\[\[([^\]]*)\]\]", r"\1", text)
    text = re.sub(r"\[https?://\S+ ([^\]]*)\]", r"\1", text)
    text = re.sub(r"\[https?://\S+\]", " ", text)
    text = re.sub(r"'{2,}", "", text)
    text = re.sub(r"^=+\s*(.*?)\s*=+\s*$", r"\n\1\n", text, flags=re.M)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


doc_file = OUT / "nq_docs.jsonl"
done = set()
if doc_file.exists():
    with open(doc_file, encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            done.add(d["url"])
print("already downloaded docs:", len(done))

with open(doc_file, "a", encoding="utf-8") as fout:
    for i, (title_key, u) in enumerate(docs.items(), start=1):
        # docs maps article title -> chosen revision URL
        if u in done:
            continue
        q = urllib.parse.urlparse(u)
        params = urllib.parse.parse_qs(q.query)
        title = title_key
        oldid = params.get("oldid", [""])[0]
        raw_url = f"https://en.wikipedia.org/w/index.php?oldid={oldid}&action=raw"
        try:
            req = urllib.request.Request(raw_url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                raw = r.read().decode("utf-8", errors="ignore")
        except Exception as e:  # noqa: BLE001
            print("FAILED", oldid, title, e, flush=True)
            with open(OUT / "nq_docs_failed.txt", "a", encoding="utf-8") as ff:
                ff.write(f"{oldid}\t{title}\t{u}\t{e}\n")
            continue
        rec = {"url": u, "title": title, "oldid": oldid,
               "raw_chars": len(raw), "text": clean_wiki(raw)}
        fout.write(json.dumps(rec, ensure_ascii=False) + "\n")
        if i % 50 == 0:
            print("docs:", i, "/", len(docs), flush=True)
        time.sleep(0.05)

n_docs = sum(1 for _ in open(doc_file, encoding="utf-8"))
print("documents saved:", n_docs)
