-- Task 5, extra step: the same answer as Task 4.4 without the large sort.
-- COUNT(DISTINCT user_key) made openGauss sort every row by category.
-- Here each buyer is first reduced to one row per category, so buyers = COUNT(*).
SELECT category,
       SUM(order_lines)                              AS order_lines,
       ROUND(SUM(revenue), 0)                        AS revenue_yuan,
       COUNT(*)                                      AS buyers,
       ROUND(SUM(price_total) / SUM(order_lines), 0) AS avg_price,
       CASE WHEN SUM(revenue) >= 5000000
             AND SUM(price_total) / SUM(order_lines) >= 150 THEN 'Invest'
            WHEN SUM(revenue) >= 1500000 THEN 'Monitor'
            ELSE 'Urgent Review'
       END                                           AS action
FROM (
    SELECT c.cid1_name_en AS category, f.user_key,
           COUNT(*) AS order_lines, SUM(f.gross_amount) AS revenue, SUM(i.listed_price) AS price_total
    FROM fact_order_line f
    JOIN dim_date     d ON d.date_key     = f.date_key
    JOIN dim_item     i ON i.item_key     = f.item_key
    JOIN dim_category c ON c.category_key = i.category_key
    WHERE d.year = 2018 AND d.quarter = 4
      AND f.year_month BETWEEN 201810 AND 201812
      AND i.listed_price IS NOT NULL
    GROUP BY c.cid1_name_en, f.user_key
) per_buyer
GROUP BY category
ORDER BY revenue_yuan DESC;
