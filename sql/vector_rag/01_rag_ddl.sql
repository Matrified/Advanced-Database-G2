-- Task 6.2: one row for each passage, with its embedding.
-- all-minilm returns 384 numbers for a text, so the column is vector(384).
CREATE TABLE rag_documents (
    chunk_id   INT NOT NULL PRIMARY KEY,
    doc_id     INT NOT NULL,          -- Wikipedia revision number of the article
    title      TEXT NOT NULL,
    chunk_no   INT NOT NULL,          -- position of the passage in the article
    content    TEXT NOT NULL,
    embedding  VECTOR(384) NOT NULL
);
