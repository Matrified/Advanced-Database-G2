-- 04_create_local_indexes.sql  (Task 5, stage "both")
-- Local indexes on the partitioned column-store table.
-- openGauss 7.0.0-RC3: global indexes are not supported on column-store partitions
-- ("Global partition index does not support column store"); LOCAL works.
CREATE INDEX idx_part_date ON fact_order_line_part (date_key) LOCAL;
CREATE INDEX idx_part_ym   ON fact_order_line_part (year_month) LOCAL;
CREATE INDEX idx_part_user ON fact_order_line_part (user_key) LOCAL;
CREATE INDEX idx_part_item ON fact_order_line_part (item_key) LOCAL;

ANALYZE fact_order_line_part;

SELECT indexname, tablename FROM pg_indexes
WHERE tablename = 'fact_order_line_part'
ORDER BY indexname;
