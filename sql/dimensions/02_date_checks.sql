-- Task 2.3: the date dimension.

-- 1. All public holidays.
SELECT * FROM dim_date WHERE is_holiday = TRUE ORDER BY full_date;

-- 2. Holidays in each quarter.
SELECT 'Q' || quarter AS quarter, COUNT(*) AS holidays
FROM dim_date
WHERE is_holiday = TRUE
GROUP BY quarter
ORDER BY quarter;

-- 3. Orders per day on holidays, weekends and working weekdays.
SELECT CASE WHEN d.is_holiday THEN 'Holiday'
            WHEN d.is_weekend THEN 'Weekend'
            ELSE 'Weekday' END             AS day_type,
       COUNT(DISTINCT d.date_key)          AS days,
       COUNT(*)                            AS order_lines,
       ROUND(COUNT(*) * 1.0 / COUNT(DISTINCT d.date_key), 1) AS lines_per_day
FROM fact_order_line f
JOIN dim_date d ON d.date_key = f.date_key
GROUP BY 1
ORDER BY lines_per_day DESC;
