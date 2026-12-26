-- Task 3.3: checks after every load.

-- 1. Row counts: raw rows minus rejected rows must equal the fact table.
SELECT 'Source (raw)' AS source, COUNT(*) AS row_count FROM stg_order_raw
UNION ALL
SELECT 'Rejected and logged', COUNT(*) FROM etl_reject_log WHERE source_file = 'user_order'
UNION ALL
SELECT 'Fact table', COUNT(*) FROM fact_order_line;

-- 2. Orphans: fact rows whose key is missing in a dimension. Every count must be 0.
SELECT 'dim_date' AS dimension, COUNT(*) AS orphans
FROM fact_order_line f LEFT JOIN dim_date d ON f.date_key = d.date_key WHERE d.date_key IS NULL
UNION ALL
SELECT 'dim_time', COUNT(*)
FROM fact_order_line f LEFT JOIN dim_time t ON f.time_key = t.time_key WHERE t.time_key IS NULL
UNION ALL
SELECT 'dim_user', COUNT(*)
FROM fact_order_line f LEFT JOIN dim_user u ON f.user_key = u.user_key WHERE u.user_key IS NULL
UNION ALL
SELECT 'dim_item', COUNT(*)
FROM fact_order_line f LEFT JOIN dim_item i ON f.item_key = i.item_key WHERE i.item_key IS NULL;

-- 3. Date range: the file covers 18 February 2018 to 18 February 2019.
SELECT MIN(date_key), MAX(date_key) FROM fact_order_line;
