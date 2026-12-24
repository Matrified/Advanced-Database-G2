-- 05_window_function_growth.sql  (Task 4.7 Advanced SQL feature: window functions)
-- Analytical problem: category revenue trend month by month. A manager needs the
-- previous month and the growth % on the same row. LAG() gives the previous row
-- without a self-join; RANK() shows the best category each month.

WITH monthly AS (
    SELECT d.year_month                    AS year_month,
           c.cid1_name                     AS category,
           SUM(f.gross_amount)             AS revenue_cny
    FROM fact_order_line f
    JOIN dim_date     d ON f.date_key = d.date_key
    JOIN dim_item     i ON f.item_key = i.item_key
    JOIN dim_category c ON i.category_key = c.category_key
    WHERE c.category_key <> 0
    GROUP BY d.year_month, c.cid1_name
),
top5 AS (
    SELECT category FROM monthly GROUP BY category ORDER BY SUM(revenue_cny) DESC LIMIT 5
)
SELECT m.category,
       m.year_month,
       ROUND(m.revenue_cny, 2)                                             AS revenue_cny,
       ROUND(LAG(m.revenue_cny) OVER (PARTITION BY m.category ORDER BY m.year_month), 2) AS prev_month_revenue,
       ROUND(100 * (m.revenue_cny - LAG(m.revenue_cny) OVER (PARTITION BY m.category ORDER BY m.year_month))
             / NULLIF(LAG(m.revenue_cny) OVER (PARTITION BY m.category ORDER BY m.year_month), 0), 1) AS mom_growth_pct,
       RANK() OVER (PARTITION BY m.year_month ORDER BY m.revenue_cny DESC) AS category_rank_in_month
FROM monthly m
WHERE m.category IN (SELECT category FROM top5)
ORDER BY m.category, m.year_month;
