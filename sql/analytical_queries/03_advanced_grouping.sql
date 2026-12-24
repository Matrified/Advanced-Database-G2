-- 03_advanced_grouping.sql  (Task 4.5 Advanced grouping)
-- Revenue by category and price band for 2018, with ROLLUP subtotals and grand total.
-- Uses COALESCE (readable labels), ROLLUP, HAVING (drop tiny groups), aggregate functions.

SELECT COALESCE(c.cid1_name, 'All categories')        AS category,
       COALESCE(i.price_band, 'All price bands')      AS price_band,
       COUNT(*)                                       AS order_lines,
       SUM(f.quantity)                                AS units,
       ROUND(SUM(f.gross_amount), 2)                  AS revenue_cny,
       ROUND(AVG(f.unit_price), 2)                    AS avg_unit_price
FROM fact_order_line f
JOIN dim_date     d ON f.date_key = d.date_key
JOIN dim_item     i ON f.item_key = i.item_key
JOIN dim_category c ON i.category_key = c.category_key
WHERE d.year = 2018
  AND c.category_key <> 0
  AND i.price_band <> 'Unknown'
GROUP BY ROLLUP (c.cid1_name, i.price_band)
HAVING SUM(f.quantity) >= 5000
ORDER BY category, price_band;
