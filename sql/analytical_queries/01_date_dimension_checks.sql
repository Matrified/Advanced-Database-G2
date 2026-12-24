-- 01_date_dimension_checks.sql
-- Task 2.3 date dimension evidence: holiday list, holiday distribution by quarter,
-- and holiday vs ordinary weekday transaction volume.

-- 1. Required query: all holiday rows in dim_date (31 rows, China public holidays)
SELECT date_key, full_date, day_name, quarter, holiday_name
FROM dim_date
WHERE is_holiday = TRUE
ORDER BY full_date;

-- 2. Holiday distribution by quarter
SELECT 'Q' || CAST(quarter AS VARCHAR) AS quarter, COUNT(*) AS holiday_dates
FROM dim_date
WHERE is_holiday = TRUE
GROUP BY quarter
ORDER BY quarter;

-- 3. Transaction volume by day type (holiday / ordinary weekday / weekend)
--    Uses real order rows only. Lines per day = order lines / calendar days in that type.
SELECT CASE WHEN d.is_holiday THEN 'Holiday'
            WHEN d.is_weekend THEN 'Weekend'
            ELSE 'Ordinary weekday' END AS day_type,
       COUNT(DISTINCT d.full_date) AS calendar_days,
       COUNT(*) AS order_lines,
       ROUND(COUNT(*) * 1.0 / COUNT(DISTINCT d.full_date), 1) AS order_lines_per_day
FROM fact_order_line f
JOIN dim_date d ON d.date_key = f.date_key
GROUP BY 1
ORDER BY 3 DESC;

-- 4. Average daily units and lines per holiday date (top 10 busiest holiday dates)
WITH day_agg AS (
    SELECT f.date_key, d.full_date, d.holiday_name,
           COUNT(*) AS order_lines, SUM(f.quantity) AS units
    FROM fact_order_line f
    JOIN dim_date d ON d.date_key = f.date_key
    WHERE d.is_holiday = TRUE
    GROUP BY f.date_key, d.full_date, d.holiday_name
)
SELECT full_date, holiday_name, order_lines, units
FROM day_agg
ORDER BY order_lines DESC
LIMIT 10;
