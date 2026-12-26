-- Task 4.8: four queries, shown here for the row table.
-- For the other two engines, change _row to _col or _mot.

-- Q1. Aggregation: monthly revenue report
EXPLAIN ANALYZE
SELECT year_month, COUNT(*) AS order_lines, SUM(gross_amount) AS revenue
FROM fact_order_line_row
GROUP BY year_month;

-- Q2. Few columns with a filter: high-value lines in November 2018
EXPLAIN ANALYZE
SELECT user_key, item_key, gross_amount
FROM fact_order_line_row
WHERE year_month = 201811 AND gross_amount >= 5000;

-- Q3. Full scan with many aggregates: annual summary
EXPLAIN ANALYZE
SELECT COUNT(*), SUM(quantity), AVG(quantity), MAX(unit_price), SUM(gross_amount), AVG(gross_amount)
FROM fact_order_line_row;

-- Q4. Point lookup: open one order line by its number
EXPLAIN ANALYZE
SELECT * FROM fact_order_line_row WHERE order_line_no = 700000;
