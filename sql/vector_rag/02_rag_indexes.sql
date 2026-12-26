-- Task 6.2: indexes, created after the load.
-- vector_cosine_ops crashed this openGauss build (7.0.0-RC3), so the index uses L2 distance.
-- Every embedding has length 1. For such vectors L2² = 2 - 2 x cosine, so both give the same order.
CREATE INDEX idx_rag_embedding_hnsw ON rag_documents
USING hnsw (embedding vector_l2_ops) WITH (m = 16, ef_construction = 64);

-- Full-text index for the comparison in Task 6.4.
CREATE INDEX idx_rag_bm25 ON rag_documents USING bm25 (content);
