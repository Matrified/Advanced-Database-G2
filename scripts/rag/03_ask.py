"""Task 6.3: answer a question with and without passages from openGauss.

Usage: python scripts/rag/03_ask.py "when is halley's comet coming around again"
"""
import sys

from common import ask_llm, embed, run_sql, to_vector

question = sys.argv[1]

# 1. Question -> embedding
vector = to_vector(embed([question])[0])

# 2. Three nearest passages in openGauss. <-> is L2 distance and uses the HNSW index.
hits = [line.split("\t") for line in run_sql(f"""
    SELECT title, chunk_no, round((embedding <-> '{vector}')::numeric, 3), content
    FROM rag_documents
    ORDER BY embedding <-> '{vector}'
    LIMIT 3;""")]

# 3. Passages + question -> prompt -> answer
context = "\n\n".join(f"{title}: {content}" for title, _, _, content in hits)
with_passages = ask_llm(
    "Answer the question in one sentence. Use only the context.\n"
    f"Context:\n{context}\n\nQuestion: {question}\nAnswer:")

# 4. The same model without passages
without_passages = ask_llm(f"Answer the question in one sentence.\nQuestion: {question}\nAnswer:")

print("Question:", question)
print("\nPassages from openGauss:")
for title, number, distance, _ in hits:
    print(f"  {distance}  {title}, passage {number}")
print("\nWithout retrieval:", without_passages)
print("\nWith retrieval:", with_passages)
