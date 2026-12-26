-- November 2018, only categories that earned at least 1,000,000 yuan.
CALL sp_monthly_category_report(201811, 1000000);

SELECT * FROM report_monthly_category
WHERE year_month = 201811
ORDER BY revenue_rank
LIMIT 5;
