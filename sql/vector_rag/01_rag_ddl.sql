-- 01_rag_ddl.sql  (Task 6.2 openGauss vector database)
-- DataVec table for Natural Questions Wikipedia chunks.
-- Embedding model: Ollama all-minilm (384 dimensions, cosine distance).
-- The HNSW index and the BM25 index are created in 02_rag_indexes.sql, after the load.
DROP TABLE IF EXISTS rag_documents;

CREATE TABLE rag_documents (
    chunk_id  INT NOT NULL PRIMARY KEY,
    doc_id    INT NOT NULL,          -- Wikipedia revision id (oldid) of the source article
    title     TEXT,                  -- article title (gold document label)
    chunk_no  INT,                   -- chunk number inside the article
    content   TEXT,                  -- chunk text
    embedding VECTOR(384)            -- all-minilm embedding of content
);

-- Open indexes for the loader
DROP INDEX IF EXISTS idx_rag_embedding_hnsw;
DROP INDEX IF EXISTS idx_rag_bm25;
