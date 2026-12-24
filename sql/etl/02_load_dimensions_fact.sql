-- 02_load_dimensions_fact.sql
-- Load the column-store dimensional model. Dimensions first, then the fact table.

-- ---------- dim_time (24 rows, calendar reference data) ----------
INSERT INTO dim_time (time_key, hour_24, hour_label, period_of_day, is_evening_peak)
SELECT h,
       h,
       lpad(CAST(h AS VARCHAR), 2, '0') || ':00',
       CASE WHEN h < 6 THEN 'Night' WHEN h < 12 THEN 'Morning'
            WHEN h < 18 THEN 'Afternoon' ELSE 'Evening' END,
       CASE WHEN h BETWEEN 19 AND 23 THEN TRUE ELSE FALSE END
FROM generate_series(0, 23) AS g(h);

-- ---------- dim_date: loaded from data/cleaned/dim_date.csv (366 rows) ----------
-- Run from gsql:  \copy dim_date from '/tmp/cit6234/dim_date.csv' with (format csv, header true)

-- ---------- dim_user: all 100,000 sampled users ----------
INSERT INTO dim_user (user_key, user_id, gender_desc, age_range, age_band)
SELECT row_number() OVER (ORDER BY user_id),
       user_id,
       'Gender code ' || CAST(gender AS VARCHAR),
       age_range,
       CASE WHEN CAST(substr(age_range, 1, 2) AS INT) <= 25 THEN 'Young (16-25)'
            WHEN CAST(substr(age_range, 1, 2) AS INT) <= 40 THEN 'Adult (26-40)'
            WHEN CAST(substr(age_range, 1, 2) AS INT) <= 55 THEN 'Middle (41-55)'
            ELSE 'Senior (56+)' END
FROM stg_user;

-- ---------- dim_category: member 0 = Unknown, then real categories from ordered items ----------
INSERT INTO dim_category (category_key, cid1, cid1_name, cid2, cid2_name, cid3, cid3_name)
VALUES (0, -1, 'Unknown category', -1, 'Unknown category', -1, 'Unknown category');

INSERT INTO dim_category (category_key, cid1, cid1_name, cid2, cid2_name, cid3, cid3_name)
SELECT row_number() OVER (ORDER BY cid3) AS category_key, cid1, cid1_name, cid2, cid2_name, cid3, cid3_name
FROM (SELECT DISTINCT ON (cid3) cid1, cid1_name, cid2, cid2_name, cid3, cid3_name
      FROM stg_item ORDER BY cid3) c;

-- ---------- dim_item: member 0 = Unknown item, then the 537,598 ordered items with metadata ----------
INSERT INTO dim_item (item_key, item_id, item_name, brand_code, listed_price, price_band, category_key, cid3)
VALUES (0, -1, 'Unknown item (no record in item_info)', NULL, NULL, 'Unknown', 0, -1);

INSERT INTO dim_item (item_key, item_id, item_name, brand_code, listed_price, price_band, category_key, cid3)
SELECT row_number() OVER (ORDER BY i.item_id) AS item_key,
       i.item_id,
       i.item_name,
       i.brand_code,
       i.price,
       CASE WHEN i.price IS NULL THEN 'Unknown'
            WHEN i.price < 50 THEN 'Low'
            WHEN i.price < 200 THEN 'Medium'
            WHEN i.price < 1000 THEN 'High'
            ELSE 'Premium' END,
       COALESCE(c.category_key, 0),
       i.cid3
FROM stg_item i
LEFT JOIN dim_category c ON c.cid3 = i.cid3 AND c.category_key <> 0;

-- ---------- fact_order_line: one row per stg_order row (real orders only) ----------
INSERT INTO fact_order_line (date_key, time_key, user_key, item_key, quantity, unit_price, gross_amount, year_month)
SELECT d.date_key,
       s.order_hour,
       u.user_key,
       COALESCE(i.item_key, 0),
       s.quantity,
       i.listed_price,
       CASE WHEN i.listed_price IS NULL THEN NULL ELSE s.quantity * i.listed_price END,
       d.year_month
FROM stg_order s
JOIN dim_date d ON d.full_date = s.order_date
JOIN dim_time t ON t.time_key = s.order_hour
JOIN dim_user u ON u.user_id = s.user_id
LEFT JOIN dim_item i ON i.item_id = s.item_id AND i.item_key <> 0;
