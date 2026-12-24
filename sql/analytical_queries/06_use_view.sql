-- 06_use_view.sql
-- Use the manager view: November 2018 top categories.
SELECT year_month, month_name, category, order_lines, units, revenue_cny, buyers
FROM vw_monthly_category_revenue
WHERE year_month = 201811
ORDER BY revenue_cny DESC
LIMIT 5;

-- The comment that documents the view
SELECT c.relname AS view_name, d.description
FROM pg_class c JOIN pg_description d ON c.oid = d.objoid
WHERE c.relname = 'vw_monthly_category_revenue' AND d.objsubid = 0;
