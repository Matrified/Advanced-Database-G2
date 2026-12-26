-- Move the tables of the earlier version into schema old_version.
-- Nothing is deleted. 02_undo.sql puts them back.
CREATE SCHEMA old_version;

ALTER TABLE stg_user                SET SCHEMA old_version;
ALTER TABLE stg_order               SET SCHEMA old_version;
ALTER TABLE stg_item                SET SCHEMA old_version;
ALTER TABLE oltp_user               SET SCHEMA old_version;
ALTER TABLE oltp_category           SET SCHEMA old_version;
ALTER TABLE oltp_item               SET SCHEMA old_version;
ALTER TABLE oltp_basket             SET SCHEMA old_version;
ALTER TABLE oltp_basket_line        SET SCHEMA old_version;
ALTER TABLE dim_date                SET SCHEMA old_version;
ALTER TABLE dim_time                SET SCHEMA old_version;
ALTER TABLE dim_user                SET SCHEMA old_version;
ALTER TABLE dim_category            SET SCHEMA old_version;
ALTER TABLE dim_item                SET SCHEMA old_version;
ALTER TABLE fact_order_line         SET SCHEMA old_version;
ALTER TABLE fact_order_line_row     SET SCHEMA old_version;
ALTER TABLE fact_order_line_col     SET SCHEMA old_version;
ALTER TABLE fact_order_line_part    SET SCHEMA old_version;
ALTER TABLE report_monthly_category SET SCHEMA old_version;
ALTER TABLE rag_cos_test            SET SCHEMA old_version;
ALTER TABLE rag_dim_test            SET SCHEMA old_version;
ALTER TABLE rag_hnsw_test           SET SCHEMA old_version;
ALTER VIEW  vw_monthly_category_revenue SET SCHEMA old_version;

-- These three own a sequence, and this openGauss build cannot move a sequence
-- to another schema, so they are renamed instead.
-- The memory-optimised table cannot change schema either.
ALTER TABLE etl_reject_log  RENAME TO old_etl_reject_log;
ALTER TABLE etl_fix_log     RENAME TO old_etl_fix_log;
ALTER TABLE order_audit_log RENAME TO old_order_audit_log;
ALTER FOREIGN TABLE fact_order_line_mot RENAME TO old_fact_order_line_mot;
ALTER INDEX etl_reject_log_pkey  RENAME TO old_etl_reject_log_pkey;
ALTER INDEX etl_fix_log_pkey     RENAME TO old_etl_fix_log_pkey;
ALTER INDEX order_audit_log_pkey RENAME TO old_order_audit_log_pkey;

-- The passages were loaded again with the new scripts.
ALTER TABLE rag_documents RENAME TO old_rag_documents;
ALTER INDEX rag_documents_pkey RENAME TO old_rag_documents_pkey;
ALTER INDEX idx_rag_bm25 RENAME TO old_idx_rag_bm25;
ALTER INDEX idx_rag_embedding_hnsw RENAME TO old_idx_rag_embedding_hnsw;
