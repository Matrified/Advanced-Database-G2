-- 02_rag_indexes.sql  (Task 6.2 / 6.4 indexes)
-- HNSW vector index for semantic retrieval and a BM25 full-text index on the same
-- content column for the keyword-retrieval comparison.
--
-- Note on the operator class: openGauss 7.0.0-RC3 (build 01b7e318) crashes the server
-- when an HNSW index is built with vector_cosine_ops (tested with 10 rows and 384 dims,
-- exit code 137). vector_l2_ops works. All-minilm embeddings have unit length, so the
-- L2 order and the cosine order are the same. The tables were loaded with L2 vectors.
DROP INDEX IF EXISTS idx_rag_embedding_hnsw;
DROP INDEX IF EXISTS idx_rag_bm25;

CREATE INDEX idx_rag_embedding_hnsw ON rag_documents
USING hnsw (embedding vector_l2_ops) WITH (m = 16, ef_construction = 64);

CREATE INDEX idx_rag_bm25 ON rag_documents USING bm25 (content);

SELECT indexname, indexdef FROM pg_indexes WHERE tablename = 'rag_documents' ORDER BY indexname;
SELECT COUNT(*) AS rag_chunks FROM rag_documents;
