-- 01_sp_monthly_category_report.sql  (Task 4.1 Stored procedure)
-- Recurring managerial task: "Give me the category revenue report for a month,
-- and hide categories below a revenue floor."
-- Parameter 1: p_year_month (YYYYMM)   Parameter 2: p_min_revenue (CNY)
-- Output: the procedure refreshes the report table report_monthly_category for that month.
-- A manager only runs:  SELECT * FROM report_monthly_category ORDER BY revenue_rank;
--
-- openGauss 7.0.0-RC3 notes (verified on 24 Dec 2026):
--   * The dollar-quoted form (AS $$ ... $$ LANGUAGE plpgsql) failed with
--     "subprogram body is not ended correctly at end of input". The AS BEGIN ... END; /
--     form works. gsql runs the CREATE when it reads the / line.
--   * An OUT REFCURSOR parameter returned "<unnamed portal 1>" instead of the named
--     cursor, so FETCH could not use it. The report table avoids this problem.

DROP TABLE IF EXISTS report_monthly_category;

CREATE TABLE report_monthly_category (
    year_month    INT,
    category      VARCHAR(100),
    order_lines   BIGINT,
    units         BIGINT,
    revenue_cny   NUMERIC(14,2),
    buyers        BIGINT,
    revenue_rank  BIGINT,
    generated_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

DROP PROCEDURE IF EXISTS sp_monthly_category_report(INT, NUMERIC);

CREATE OR REPLACE PROCEDURE sp_monthly_category_report(
    p_year_month  IN  INT,
    p_min_revenue IN  NUMERIC
)
AS
BEGIN
    DELETE FROM report_monthly_category WHERE year_month = p_year_month;

    INSERT INTO report_monthly_category
        (year_month, category, order_lines, units, revenue_cny, buyers, revenue_rank)
    SELECT p_year_month,
           c.cid1_name,
           COUNT(*),
           SUM(f.quantity),
           ROUND(SUM(f.gross_amount), 2),
           COUNT(DISTINCT f.user_key),
           RANK() OVER (ORDER BY SUM(f.gross_amount) DESC)
    FROM fact_order_line f
    JOIN dim_date     d ON f.date_key = d.date_key
    JOIN dim_item     i ON f.item_key = i.item_key
    JOIN dim_category c ON i.category_key = c.category_key
    WHERE d.year_month = p_year_month
      AND c.category_key <> 0
    GROUP BY c.cid1_name
    HAVING COALESCE(SUM(f.gross_amount), 0) >= p_min_revenue;

    RAISE INFO 'Monthly category report refreshed for %', p_year_month;
END;
/

DROP PROCEDURE IF EXISTS p_test1;
DROP PROCEDURE IF EXISTS p_test2;
