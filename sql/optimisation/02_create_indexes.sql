-- 02_create_indexes.sql  (Task 5, stage "indexes only")
-- Indexes follow the access pattern of the Task 4.4 / Task 5 query:
--   * fact_order_line is filtered on date_key and year_month, and joined on user_key / item_key
--   * dim_item is joined and filtered by category_key and listed_price
CREATE INDEX idx_fact_order_line_date   ON fact_order_line (date_key);
CREATE INDEX idx_fact_order_line_ym     ON fact_order_line (year_month);
CREATE INDEX idx_fact_order_line_user   ON fact_order_line (user_key);
CREATE INDEX idx_fact_order_line_item   ON fact_order_line (item_key);
CREATE INDEX idx_dim_item_category      ON dim_item (category_key);

-- Refresh statistics is not needed for column-store min/max pruning, but keep it current.
ANALYZE fact_order_line;
ANALYZE dim_item;

SELECT indexname, tablename FROM pg_indexes
WHERE indexname LIKE 'idx_fact_order_line_%' OR indexname = 'idx_dim_item_category'
ORDER BY indexname;
