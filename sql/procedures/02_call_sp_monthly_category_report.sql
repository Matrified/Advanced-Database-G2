-- 02_call_sp_monthly_category_report.sql
-- Execute the stored procedure for November 2018 (the 11.11 shopping peak) with a
-- 1,000,000 CNY revenue floor, then read the manager report (first 5 rows).
CALL sp_monthly_category_report(201811, 1000000);

SELECT year_month, revenue_rank, category, order_lines, units, revenue_cny, buyers, generated_at
FROM report_monthly_category
ORDER BY revenue_rank
LIMIT 5;
