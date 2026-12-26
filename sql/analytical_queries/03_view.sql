-- Task 4.6: a view the category manager can open every month.
CREATE OR REPLACE VIEW vw_monthly_category_revenue AS
SELECT d.year_month,
       c.cid1_name_en                 AS category,
       COUNT(*)                       AS order_lines,
       SUM(f.quantity)                AS units,
       ROUND(SUM(f.gross_amount), 0)  AS revenue_yuan,
       COUNT(DISTINCT f.user_key)     AS buyers
FROM fact_order_line f
JOIN dim_date     d ON d.date_key     = f.date_key
JOIN dim_item     i ON i.item_key     = f.item_key
JOIN dim_category c ON c.category_key = i.category_key
WHERE c.category_key <> 0
GROUP BY d.year_month, c.cid1_name_en;

COMMENT ON VIEW vw_monthly_category_revenue IS
'Which product categories earn the most each month, and from how many buyers?';
