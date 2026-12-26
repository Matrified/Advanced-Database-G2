-- Extract: copy the source files into staging.
-- scripts/etl/build_all.sh puts the files in /tmp/jd inside the container first.
\copy stg_user FROM '/tmp/jd/user' WITH (FORMAT csv, HEADER true)
\copy stg_order_raw (source_line, user_id, item_id, quantity, order_time, order_date) FROM '/tmp/jd/user_order_numbered.csv' WITH (FORMAT csv)
\copy stg_item FROM '/tmp/jd/items_clean.csv' WITH (FORMAT csv, HEADER true)
\copy etl_reject_log (source_file, source_line, record_key, issue_code, action, raw_value) FROM '/tmp/jd/item_rejects.csv' WITH (FORMAT csv, HEADER true)
\copy etl_fix_log (source_file, source_line, record_key, issue_code, action, raw_value) FROM '/tmp/jd/item_fixes.csv' WITH (FORMAT csv, HEADER true)

-- Five simulated bad rows. They test rules that the real file never breaks.
INSERT INTO stg_order_raw VALUES
    (9000001, NULL,     '4803330', '1',  '2018-06-10 22:11:02', '2018-06-10', TRUE),  -- no user
    (9000002, '999999', '4803330', '1',  '2018-06-10 22:11:02', '2018-06-10', TRUE),  -- user does not exist
    (9000003, '0',      '4803330', '-2', '2018-06-10 22:15:00', '2018-06-10', TRUE),  -- negative quantity
    (9000004, '0',      '4803330', '1',  '10/06/2018 22:11',    '2018-06-10', TRUE),  -- wrong date format
    (9000005, '0',      '4803330', '2',  '2018-06-10 22:11:02', '2018-06-10', TRUE);  -- copy of line 2

SELECT 'stg_order_raw' AS table_name, COUNT(*) AS row_count FROM stg_order_raw
UNION ALL SELECT 'stg_user', COUNT(*) FROM stg_user
UNION ALL SELECT 'stg_item', COUNT(*) FROM stg_item;
