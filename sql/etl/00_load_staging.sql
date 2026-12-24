-- 00_load_staging.sql
-- gsql meta-commands (\copy). Run from a gsql session on database cit6234.
-- Files are copied into the container at /tmp/cit6234/ before this script runs.
\copy stg_user from '/tmp/cit6234/stg_user.csv' with (format csv, header true)
\copy stg_order from '/tmp/cit6234/stg_order.csv' with (format csv, header true)
\copy stg_item from '/tmp/cit6234/stg_item.csv' with (format csv, header true)
\copy etl_reject_log (source_file, source_line, record_key, issue_code, action, raw_value) from '/tmp/cit6234/reject_log.csv' with (format csv, header true)
\copy etl_fix_log (source_file, source_line, record_key, issue_code, action, raw_value) from '/tmp/cit6234/fix_log.csv' with (format csv, header true)

SELECT 'stg_user' AS table_name, COUNT(*) AS rows FROM stg_user
UNION ALL SELECT 'stg_order', COUNT(*) FROM stg_order
UNION ALL SELECT 'stg_item', COUNT(*) FROM stg_item
UNION ALL SELECT 'etl_reject_log', COUNT(*) FROM etl_reject_log
UNION ALL SELECT 'etl_fix_log', COUNT(*) FROM etl_fix_log;
