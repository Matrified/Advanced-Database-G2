# Task 6.3 RAG demonstration

Models: embedding `all-minilm` (384-d), generator `deepseek-r1:1.5b` via Ollama. Retrieval: openGauss DataVec HNSW index (L2, equivalent to cosine for unit-length embeddings), top 3 chunks; cosine similarity is shown.


## Question: who determines the size of the supreme court

**Gold answer (Natural Questions):** Congress added

**Retrieved chunks:** Supreme Court of the United States (chunk 1, cosine 0.658), Supreme Court of the United States (chunk 11, cosine 0.646), Supreme Court of the United States (chunk 0, cosine 0.622)

**LLM without retrieval:** The size of the Supreme Court is determined by the qualifications of the individual justices, not the number of members.

**LLM with openGauss RAG:** The context does not provide any information about who determines the size of the Supreme Court. It focuses on the composition and history of the Court but does not mention any specific person or group making that determination.

Answer: The context does not contain the information needed to determine who decides the size of the Supreme Court.


## Question: where is the supreme court of the united states located

**Gold answer (Natural Questions):** Washington, D.C.,

**Retrieved chunks:** Supreme Court of the United States (chunk 0, cosine 0.708), Supreme Court of the United States (chunk 103, cosine 0.654), Supreme Court of the United States (chunk 1, cosine 0.634)

**LLM without retrieval:** The Supreme Court of the United States is located in Washington, D.C.

**LLM with openGauss RAG:** The Supreme Court of the United States is located in Washington, D.C.


## Question: when is halley's comet coming around again

**Gold answer (Natural Questions):** mid-2061.

**Retrieved chunks:** Halley's Comet (chunk 34, cosine 0.757), Halley's Comet (chunk 0, cosine 0.746), Halley's Comet (chunk 42, cosine 0.715)

**LLM without retrieval:** Halley's Comet will come around again in 2039.

**LLM with openGauss RAG:** Halley's Comet will return again in mid-2061, following a 74–79 year cycle, with its perihelion expected in July 2061.
