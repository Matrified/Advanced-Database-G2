-- 02_complex_query.sql  (Task 4.4 Complex query)
-- Manager question: "In Q4 2018 (the National Day week and the November-December peak),
-- which top-level categories should we invest in, watch, or review?"
-- 5 tables joined, WHERE filter, CASE creates three action segments.

SELECT c.cid1_name                                             AS category,
       COUNT(*)                                                AS order_lines,
       SUM(f.quantity)                                         AS units,
       ROUND(SUM(f.gross_amount), 2)                           AS revenue_cny,
       COUNT(DISTINCT f.user_key)                              AS buyers,
       ROUND(AVG(i.listed_price), 2)                           AS avg_listed_price,
       CASE
           WHEN SUM(f.gross_amount) >= 5000000 AND AVG(i.listed_price) >= 150 THEN 'Invest - expand range'
           WHEN SUM(f.gross_amount) >= 1500000 THEN 'Monitor - keep stock'
           ELSE 'Review - low value'
       END                                                     AS action_segment
FROM fact_order_line f
JOIN dim_date     d ON f.date_key  = d.date_key
JOIN dim_user     u ON f.user_key  = u.user_key
JOIN dim_item     i ON f.item_key  = i.item_key
JOIN dim_category c ON i.category_key = c.category_key
WHERE d.year = 2018
  AND d.quarter = 4
  AND c.category_key <> 0
  AND i.listed_price IS NOT NULL
GROUP BY c.cid1_name
ORDER BY revenue_cny DESC;
