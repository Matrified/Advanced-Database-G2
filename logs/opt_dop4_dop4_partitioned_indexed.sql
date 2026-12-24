SET query_dop = 4;
-- 01_task5_query_template.sql  (Task 5)
-- The Task 4.4 complex query, with an explicit month filter on the fact table
-- (f.year_month BETWEEN 201810 AND 201812) so that partition pruning can work.
-- The filter gives the same answer as "year = 2018 AND quarter = 4".
-- fact_order_line_part is replaced by scripts/etl/05_bench_task5.py
EXPLAIN (ANALYZE, TIMING ON)
SELECT c.cid1_name                                             AS category,
       COUNT(*)                                                AS order_lines,
       SUM(f.quantity)                                         AS units,
       CAST(SUM(f.gross_amount) AS NUMERIC(18,2))              AS revenue_cny,
       COUNT(DISTINCT f.user_key)                              AS buyers,
       CAST(AVG(i.listed_price) AS NUMERIC(10,2))              AS avg_listed_price,
       CASE
           WHEN SUM(f.gross_amount) >= 5000000 AND AVG(i.listed_price) >= 150 THEN 'Invest - expand range'
           WHEN SUM(f.gross_amount) >= 1500000 THEN 'Monitor - keep stock'
           ELSE 'Review - low value'
       END                                                     AS action_segment
FROM fact_order_line_part f
JOIN dim_date     d ON f.date_key    = d.date_key
JOIN dim_user     u ON f.user_key    = u.user_key
JOIN dim_item     i ON f.item_key    = i.item_key
JOIN dim_category c ON i.category_key = c.category_key
WHERE d.year = 2018
  AND d.quarter = 4
  AND f.year_month BETWEEN 201810 AND 201812
  AND c.category_key <> 0
  AND i.listed_price IS NOT NULL
GROUP BY c.cid1_name
ORDER BY revenue_cny DESC;
