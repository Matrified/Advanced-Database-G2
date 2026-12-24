-- 02_feature_check.sql
-- Purpose: prove that the running openGauss build supports the features needed by the assignment.
-- Run in database cit6234. Drop the test tables at the end.

-- ---------------------------------------------------------------
-- 1. Column-store table (Task 2 DDL and Task 4.8)
-- ---------------------------------------------------------------
DROP TABLE IF EXISTS feat_col_test;
CREATE TABLE feat_col_test (id INT, amount NUMERIC(10,2))
WITH (ORIENTATION = COLUMN);
INSERT INTO feat_col_test VALUES (1, 10.50), (2, 20.25), (3, 0.00);
SELECT COUNT(*) AS rows_col, SUM(amount) AS total_col FROM feat_col_test;
SELECT relname, reloptions FROM pg_class WHERE relname = 'feat_col_test';
DROP TABLE feat_col_test;

-- ---------------------------------------------------------------
-- 2. DataVec vector type and HNSW index (Task 6)
-- ---------------------------------------------------------------
DROP TABLE IF EXISTS feat_vec_test;
CREATE TABLE feat_vec_test (id INT, emb VECTOR(4));
INSERT INTO feat_vec_test VALUES
  (1, '[1,0,0,0]'), (2, '[0,1,0,0]'), (3, '[0.95,0.05,0,0]');
CREATE INDEX idx_feat_vec_hnsw ON feat_vec_test
  USING hnsw (emb vector_l2_ops) WITH (m = 16, ef_construction = 64);
SELECT id, emb <-> '[1,0,0,0]' AS l2_distance
FROM feat_vec_test ORDER BY emb <-> '[1,0,0,0]' LIMIT 3;
SELECT indexname, indexdef FROM pg_indexes WHERE tablename = 'feat_vec_test';
DROP TABLE feat_vec_test;

-- ---------------------------------------------------------------
-- 3. BM25 full-text index (Task 6.4 comparison)
-- ---------------------------------------------------------------
DROP TABLE IF EXISTS feat_bm25_test;
CREATE TABLE feat_bm25_test (id INT, document TEXT);
INSERT INTO feat_bm25_test VALUES
  (1, 'the quick brown fox jumps over the lazy dog'),
  (2, 'database warehouse query optimisation with column store'),
  (3, 'vector search retrieves similar documents with an index');
CREATE INDEX idx_feat_bm25 ON feat_bm25_test USING bm25 (document);
-- Note: the BM25 score operator <&> needs an indexscan hint, else openGauss raises
-- "No BM25 index is used to the scan, please check the plan."
SELECT /*+ indexscan(feat_bm25_test idx_feat_bm25) */
       id, document <&> 'vector search documents' AS bm25_score
FROM feat_bm25_test ORDER BY document <&> 'vector search documents' DESC LIMIT 3;
DROP TABLE feat_bm25_test;

-- ---------------------------------------------------------------
-- 4. MOT (memory-optimised table) (Task 4.8)
--    Needs enable_incremental_checkpoint = off (already set).
-- ---------------------------------------------------------------
-- MOT index columns must be NOT NULL (error: "Can't create index on nullable columns")
DROP FOREIGN TABLE IF EXISTS feat_mot_test;
CREATE FOREIGN TABLE feat_mot_test (id INT NOT NULL, amount NUMERIC(10,2)) SERVER mot_server;
INSERT INTO feat_mot_test VALUES (1, 10.50), (2, 20.25), (3, 0.00);
SELECT COUNT(*) AS rows_mot, SUM(amount) AS total_mot FROM feat_mot_test;
CREATE INDEX idx_feat_mot_test ON feat_mot_test (id);
EXPLAIN (ANALYZE, TIMING OFF) SELECT COUNT(*) FROM feat_mot_test WHERE id = 2;
DROP FOREIGN TABLE feat_mot_test;
