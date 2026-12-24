-- 03_verify.sql
-- Task 3.3 verification queries (run after every ETL load).

-- 1. Row count reconciliation: staging orders vs fact table
SELECT 'staging_order_rows' AS check_name, COUNT(*) AS value FROM stg_order
UNION ALL
SELECT 'fact_order_line_rows', COUNT(*) FROM fact_order_line;

-- 2. Orphan record check: must return 0 for every dimension
SELECT 'orphan_dim_date' AS check_name, COUNT(*) AS value FROM fact_order_line f
LEFT JOIN dim_date d ON f.date_key = d.date_key WHERE d.date_key IS NULL
UNION ALL
SELECT 'orphan_dim_time', COUNT(*) FROM fact_order_line f
LEFT JOIN dim_time t ON f.time_key = t.time_key WHERE t.time_key IS NULL
UNION ALL
SELECT 'orphan_dim_user', COUNT(*) FROM fact_order_line f
LEFT JOIN dim_user u ON f.user_key = u.user_key WHERE u.user_key IS NULL
UNION ALL
SELECT 'orphan_dim_item', COUNT(*) FROM fact_order_line f
LEFT JOIN dim_item i ON f.item_key = i.item_key WHERE i.item_key IS NULL;

-- 3. Date range check
SELECT MIN(d.full_date) AS min_order_date, MAX(d.full_date) AS max_order_date,
       MIN(f.date_key) AS min_date_key, MAX(f.date_key) AS max_date_key
FROM fact_order_line f JOIN dim_date d ON d.date_key = f.date_key;

-- 4. Dimension row counts
SELECT 'dim_date' AS table_name, COUNT(*) AS rows FROM dim_date
UNION ALL SELECT 'dim_time', COUNT(*) FROM dim_time
UNION ALL SELECT 'dim_user', COUNT(*) FROM dim_user
UNION ALL SELECT 'dim_category', COUNT(*) FROM dim_category
UNION ALL SELECT 'dim_item', COUNT(*) FROM dim_item
UNION ALL SELECT 'fact_order_line', COUNT(*) FROM fact_order_line;

-- 5. Fact rows mapped to the Unknown item (692 ordered items with no item_info record)
SELECT COUNT(*) AS rows_on_unknown_item FROM fact_order_line WHERE item_key = 0;

-- 6. Quantity and amount sanity
SELECT SUM(quantity) AS total_units,
       COUNT(gross_amount) AS rows_with_price,
       COUNT(*) - COUNT(gross_amount) AS rows_without_price,
       ROUND(AVG(gross_amount), 2) AS avg_line_amount,
       ROUND(SUM(gross_amount), 2) AS total_gross_amount
FROM fact_order_line;
