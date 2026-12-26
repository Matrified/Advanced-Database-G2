-- Transform: check every raw order row, log the problems, keep the good rows.

-- Step 1. Repair the time and give each bad row an issue code.
-- 12,005 times in the file stop after the minutes ('2018-06-17 15:25:').
-- The seconds are lost, so they are set to 00.
CREATE TEMP TABLE order_check AS
SELECT r.source_line, r.user_id, r.item_id, r.quantity, r.order_time,
       CASE WHEN r.order_time ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}:$'
            THEN r.order_time || '00'
            ELSE r.order_time
       END AS fixed_time,
       CASE WHEN r.user_id IS NULL                           THEN 'MISSING_USER'
            WHEN u.user_id IS NULL                           THEN 'UNKNOWN_USER'
            WHEN r.quantity IS NULL
              OR r.quantity !~ '^[1-9][0-9]*$'               THEN 'BAD_QUANTITY'
            WHEN r.order_time IS NULL
              OR r.order_time !~ '^[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}:([0-9]{2})?$'
                                                             THEN 'BAD_DATE_FORMAT'
       END AS issue_code
FROM stg_order_raw r
LEFT JOIN stg_user u ON CAST(u.user_id AS TEXT) = r.user_id;

-- Step 2. The same user, item and time twice is a duplicate. Keep the first line.
CREATE TEMP TABLE order_numbered AS
SELECT c.*,
       ROW_NUMBER() OVER (PARTITION BY user_id, item_id, fixed_time
                          ORDER BY source_line) AS copy_no
FROM order_check c
WHERE issue_code IS NULL;

-- Step 3. Log what is refused.
INSERT INTO etl_reject_log (source_file, source_line, record_key, issue_code, action, raw_value)
SELECT 'user_order', source_line, user_id || '|' || item_id, issue_code, 'REJECTED',
       'quantity=' || quantity || ' time=' || order_time
FROM order_check
WHERE issue_code IS NOT NULL
UNION ALL
SELECT 'user_order', source_line, user_id || '|' || item_id, 'DUPLICATE_ROW', 'REJECTED',
       'quantity=' || quantity || ' time=' || order_time
FROM order_numbered
WHERE copy_no > 1;

-- Step 4. Keep the good rows and log the repaired ones.
INSERT INTO stg_order (order_line_no, user_id, item_id, quantity, order_datetime)
SELECT source_line, CAST(user_id AS INT), CAST(item_id AS BIGINT), CAST(quantity AS INT),
       CAST(fixed_time AS TIMESTAMP)
FROM order_numbered
WHERE copy_no = 1;

INSERT INTO etl_fix_log (source_file, source_line, record_key, issue_code, action, raw_value)
SELECT 'user_order', source_line, user_id || '|' || item_id, 'MISSING_SECONDS', 'SET_SECONDS_TO_00',
       order_time
FROM order_numbered
WHERE copy_no = 1 AND order_time <> fixed_time;

-- Step 5. Ordered items that have no usable record in item_info.
INSERT INTO etl_fix_log (source_file, source_line, record_key, issue_code, action, raw_value)
SELECT 'user_order', NULL, CAST(s.item_id AS VARCHAR), 'ITEM_NOT_IN_ITEM_INFO', 'USED_UNKNOWN_ITEM',
       'order lines: ' || COUNT(*)
FROM stg_order s
LEFT JOIN stg_item i ON i.item_id = s.item_id
WHERE i.item_id IS NULL
GROUP BY s.item_id;

ANALYZE stg_order;
ANALYZE stg_item;
ANALYZE stg_user;

SELECT issue_code, action, COUNT(*) AS row_count FROM etl_reject_log GROUP BY issue_code, action
UNION ALL
SELECT issue_code, action, COUNT(*) FROM etl_fix_log GROUP BY issue_code, action
ORDER BY action, row_count DESC;
