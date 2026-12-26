-- Load the dimensions.

-- Dates: one row for each day from the first order to the last.
-- Holidays follow the official Chinese holiday notices for 2018 and 2019.
INSERT INTO dim_date
SELECT CAST(to_char(d, 'YYYYMMDD') AS INT), CAST(d AS DATE), trim(to_char(d, 'Day')),
       extract(isodow FROM d), extract(day FROM d), extract(week FROM d),
       extract(month FROM d), trim(to_char(d, 'Month')), extract(quarter FROM d),
       extract(year FROM d), CAST(to_char(d, 'YYYYMM') AS INT),
       extract(isodow FROM d) >= 6,
       holiday_name IS NOT NULL, holiday_name
FROM (
    SELECT d,
           CASE WHEN d BETWEEN DATE '2018-02-15' AND DATE '2018-02-21' THEN 'Spring Festival'
                WHEN d BETWEEN DATE '2018-04-05' AND DATE '2018-04-07' THEN 'Qingming Festival'
                WHEN d BETWEEN DATE '2018-04-29' AND DATE '2018-05-01' THEN 'Labour Day'
                WHEN d BETWEEN DATE '2018-06-16' AND DATE '2018-06-18' THEN 'Dragon Boat Festival'
                WHEN d BETWEEN DATE '2018-09-22' AND DATE '2018-09-24' THEN 'Mid-Autumn Festival'
                WHEN d BETWEEN DATE '2018-10-01' AND DATE '2018-10-07' THEN 'National Day'
                WHEN d BETWEEN DATE '2018-12-30' AND DATE '2019-01-01' THEN 'New Year'
                WHEN d BETWEEN DATE '2019-02-04' AND DATE '2019-02-10' THEN 'Spring Festival'
           END AS holiday_name
    FROM generate_series(TIMESTAMP '2018-02-18', TIMESTAMP '2019-02-18', INTERVAL '1 day') AS g (d)
) days;

INSERT INTO dim_time
SELECT h, lpad(CAST(h AS VARCHAR), 2, '0') || ':00',
       CASE WHEN h < 6 THEN 'Night' WHEN h < 12 THEN 'Morning'
            WHEN h < 18 THEN 'Afternoon' ELSE 'Evening' END,
       h >= 19
FROM generate_series(0, 23) AS g (h);

INSERT INTO dim_user
SELECT ROW_NUMBER() OVER (ORDER BY user_id), user_id, gender, age_range,
       CASE WHEN CAST(substr(age_range, 1, 2) AS INT) <= 25 THEN 'Young (16-25)'
            WHEN CAST(substr(age_range, 1, 2) AS INT) <= 40 THEN 'Adult (26-40)'
            WHEN CAST(substr(age_range, 1, 2) AS INT) <= 55 THEN 'Middle (41-55)'
            ELSE 'Senior (56+)' END
FROM oltp_user;

-- The three category levels are joined back into one table, so a report needs one join.
INSERT INTO dim_category
SELECT ROW_NUMBER() OVER (ORDER BY l3.cid3) - 1,     -- cid3 = -1 sorts first, so Unknown gets key 0
       l1.cid1, l1.cid1_name, l1.cid1_name_en, l2.cid2, l2.cid2_name, l3.cid3, l3.cid3_name
FROM oltp_category_level3 l3
JOIN oltp_category_level2 l2 ON l2.cid2 = l3.cid2
JOIN oltp_category_level1 l1 ON l1.cid1 = l2.cid1;

-- Key 0 is the Unknown item. It receives the order lines of items we have no record for.
INSERT INTO dim_item VALUES (0, -1, 'Unknown item', NULL, NULL, 'Unknown', 0);

INSERT INTO dim_item
SELECT ROW_NUMBER() OVER (ORDER BY i.item_id), i.item_id, i.item_name, i.brand_code, i.price,
       CASE WHEN i.price IS NULL THEN 'Unknown'
            WHEN i.price < 50    THEN 'Low'
            WHEN i.price < 200   THEN 'Medium'
            WHEN i.price < 1000  THEN 'High'
            ELSE 'Premium' END,
       c.category_key
FROM oltp_item i
JOIN dim_category c ON c.cid3 = i.cid3
WHERE i.cid3 <> -1;

ANALYZE dim_date;
ANALYZE dim_time;
ANALYZE dim_user;
ANALYZE dim_category;
ANALYZE dim_item;

SELECT 'dim_date' AS table_name, COUNT(*) AS row_count FROM dim_date
UNION ALL SELECT 'dim_time', COUNT(*) FROM dim_time
UNION ALL SELECT 'dim_user', COUNT(*) FROM dim_user
UNION ALL SELECT 'dim_category', COUNT(*) FROM dim_category
UNION ALL SELECT 'dim_item', COUNT(*) FROM dim_item;
