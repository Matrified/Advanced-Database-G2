-- 01_load_oltp.sql
-- Load the 3NF operational model (row-store) from the staging tables.
-- Real records only. The 692 ordered items without item_info data get the
-- "Unknown" category (-1) and a placeholder item row, so the FK stays valid.

INSERT INTO oltp_category (cid3, cid3_name, cid2, cid2_name, cid1, cid1_name)
VALUES (-1, 'Unknown category', -1, 'Unknown category', -1, 'Unknown category');

INSERT INTO oltp_category (cid3, cid3_name, cid2, cid2_name, cid1, cid1_name)
SELECT DISTINCT ON (cid3) cid3, cid3_name, cid2, cid2_name, cid1, cid1_name
FROM stg_item
ORDER BY cid3;

INSERT INTO oltp_user (user_id, gender, age_range)
SELECT user_id, gender, age_range FROM stg_user;

INSERT INTO oltp_item (item_id, cid3, brand_code, price, item_name, seg_name)
SELECT item_id, cid3, brand_code, price, item_name, seg_name FROM stg_item;

INSERT INTO oltp_item (item_id, cid3, brand_code, price, item_name, seg_name)
SELECT DISTINCT s.item_id, -1, NULL, NULL, 'Unknown item (no record in item_info)', NULL
FROM stg_order s
LEFT JOIN stg_item i ON i.item_id = s.item_id
WHERE i.item_id IS NULL;

INSERT INTO oltp_basket (user_id, basket_datetime)
SELECT DISTINCT user_id, order_datetime FROM stg_order;

INSERT INTO oltp_basket_line (user_id, basket_datetime, item_id, quantity)
SELECT user_id, order_datetime, item_id, quantity FROM stg_order;

-- Record the unknown-item decision in the ETL log
INSERT INTO etl_fix_log (source_file, source_line, record_key, issue_code, action, raw_value)
SELECT 'user_order', NULL, CAST(COUNT(DISTINCT s.item_id) AS VARCHAR), 'ITEM_MISSING_IN_ITEM_INFO',
       'MAPPED_TO_UNKNOWN_ITEM',
       'order rows: ' || CAST(COUNT(*) AS VARCHAR)
FROM stg_order s LEFT JOIN stg_item i ON i.item_id = s.item_id WHERE i.item_id IS NULL;
