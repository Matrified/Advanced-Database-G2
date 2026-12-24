-- 03_queries_template.sql
-- Storage-engine comparison (Task 4.8). fact_order_line_col is replaced by the driver script.
-- Same schema, same real rows (1,458,161) in all three tables.
-- Run: scripts/etl/04_bench_storage.py

\echo ===Q1 aggregation: monthly revenue report===
EXPLAIN (ANALYZE, TIMING ON)
SELECT year_month,
       COUNT(*) AS order_lines,
       SUM(quantity) AS units,
       CAST(SUM(gross_amount) AS NUMERIC(18,2)) AS revenue_cny
FROM fact_order_line_col
GROUP BY year_month
ORDER BY year_month;

\echo ===Q2 selective columns with filter: high-value lines in Nov 2018===
EXPLAIN (ANALYZE, TIMING ON)
SELECT date_key, user_key, item_key, gross_amount
FROM fact_order_line_col
WHERE year_month = 201811
  AND gross_amount >= 5000
ORDER BY gross_amount DESC
LIMIT 100;

\echo ===Q3 full scan with multiple aggregations: annual BI summary===
EXPLAIN (ANALYZE, TIMING ON)
SELECT COUNT(*) AS total_lines,
       SUM(quantity) AS total_units,
       CAST(AVG(CAST(quantity AS DOUBLE PRECISION)) AS NUMERIC(18,2)) AS avg_units,
       MAX(unit_price) AS max_price,
       MIN(unit_price) AS min_price,
       CAST(SUM(gross_amount) AS NUMERIC(18,2)) AS total_gross_amount,
       CAST(AVG(gross_amount) AS NUMERIC(18,2)) AS avg_gross_amount
FROM fact_order_line_col;
