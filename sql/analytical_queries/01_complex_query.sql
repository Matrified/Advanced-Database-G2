-- Task 4.4: which categories should we invest in, watch or review,
-- based on the last quarter of 2018?
-- Task 5 runs this same text on four versions of the fact table.
SELECT c.cid1_name_en                 AS category,
       COUNT(*)                       AS order_lines,
       ROUND(SUM(f.gross_amount), 0)  AS revenue_yuan,
       COUNT(DISTINCT f.user_key)     AS buyers,
       ROUND(AVG(i.listed_price), 0)  AS avg_price,
       CASE WHEN SUM(f.gross_amount) >= 5000000 AND AVG(i.listed_price) >= 150 THEN 'Invest'
            WHEN SUM(f.gross_amount) >= 1500000 THEN 'Monitor'
            ELSE 'Urgent Review'
       END                            AS action
FROM fact_order_line f
JOIN dim_date     d ON d.date_key     = f.date_key
JOIN dim_item     i ON i.item_key     = f.item_key
JOIN dim_category c ON c.category_key = i.category_key
WHERE d.year = 2018 AND d.quarter = 4
  AND f.year_month BETWEEN 201810 AND 201812
  AND i.listed_price IS NOT NULL
GROUP BY c.cid1_name_en
ORDER BY revenue_yuan DESC;
