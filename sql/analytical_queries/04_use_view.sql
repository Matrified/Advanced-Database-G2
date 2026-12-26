SELECT *
FROM vw_monthly_category_revenue
WHERE year_month = 201811
ORDER BY revenue_yuan DESC
LIMIT 5;
