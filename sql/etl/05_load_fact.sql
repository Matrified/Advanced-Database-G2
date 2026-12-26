-- Load the fact table: replace each source id with its dimension key.
INSERT INTO fact_order_line
SELECT s.order_line_no,
       d.date_key,
       t.time_key,
       u.user_key,
       COALESCE(i.item_key, 0),            -- 0 = Unknown item, so no line is lost
       s.quantity,
       i.listed_price,
       s.quantity * i.listed_price,
       d.year_month
FROM stg_order s
-- Join on the date number. CAST(... AS DATE) keeps the time of day in this
-- openGauss mode, so it would match only the orders placed at midnight.
JOIN dim_date d ON d.date_key  = CAST(to_char(s.order_datetime, 'YYYYMMDD') AS INT)
JOIN dim_time t ON t.time_key  = extract(hour FROM s.order_datetime)
JOIN dim_user u ON u.user_id   = s.user_id
LEFT JOIN dim_item i ON i.item_id = s.item_id
ORDER BY s.order_line_no;

ANALYZE fact_order_line;

SELECT COUNT(*) AS fact_rows FROM fact_order_line;
