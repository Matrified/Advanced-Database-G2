-- Task 4.7: month-on-month growth, using LAG().
-- February 2018 starts on the 18th and February 2019 ends on the 18th,
-- so both part months are left out.
WITH monthly AS (
    SELECT f.year_month, c.cid1_name_en AS category, SUM(f.gross_amount) AS revenue
    FROM fact_order_line f
    JOIN dim_item     i ON i.item_key     = f.item_key
    JOIN dim_category c ON c.category_key = i.category_key
    WHERE f.year_month BETWEEN 201803 AND 201901
    GROUP BY f.year_month, c.cid1_name_en
), growth AS (
    SELECT category, year_month, revenue,
           LAG(revenue) OVER (PARTITION BY category ORDER BY year_month) AS previous
    FROM monthly
)
SELECT category, year_month,
       ROUND(revenue, 0)                              AS revenue_yuan,
       ROUND(previous, 0)                             AS previous_month,
       ROUND(100 * (revenue - previous) / previous, 1) AS growth_pct
FROM growth
WHERE category = 'Mobile Phones'
ORDER BY year_month;
