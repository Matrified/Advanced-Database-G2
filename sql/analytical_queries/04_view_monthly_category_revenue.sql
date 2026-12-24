-- 04_view_monthly_category_revenue.sql  (Task 4.6 View)
-- Reusable managerial dashboard view: monthly revenue, units and buyers per
-- top-level category. View name states the business purpose.

CREATE OR REPLACE VIEW vw_monthly_category_revenue AS
SELECT d.year_month                              AS year_month,
       d.month_name                              AS month_name,
       d.year                                    AS year,
       c.cid1_name                               AS category,
       COUNT(*)                                  AS order_lines,
       SUM(f.quantity)                           AS units,
       ROUND(SUM(f.gross_amount), 2)             AS revenue_cny,
       COUNT(DISTINCT f.user_key)                AS buyers
FROM fact_order_line f
JOIN dim_date     d ON f.date_key = d.date_key
JOIN dim_item     i ON f.item_key = i.item_key
JOIN dim_category c ON i.category_key = c.category_key
WHERE c.category_key <> 0
GROUP BY d.year_month, d.month_name, d.year, c.cid1_name;

COMMENT ON VIEW vw_monthly_category_revenue IS
'Business question answered: which top-level product categories earn the most revenue each month, from how many buyers and order lines? Used by the category manager for monthly review.';
