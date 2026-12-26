-- Task 4.1: the monthly category report, for any month and any revenue floor.
CREATE TABLE report_monthly_category (
    year_month    INT,
    revenue_rank  INT,
    category      VARCHAR(40),
    order_lines   INT,
    units         INT,
    revenue_yuan  NUMERIC(14,0),
    buyers        INT,
    generated_at  TIMESTAMP(0) DEFAULT CURRENT_TIMESTAMP
);

CREATE OR REPLACE PROCEDURE sp_monthly_category_report(p_year_month INT, p_min_revenue NUMERIC)
AS
BEGIN
    DELETE FROM report_monthly_category WHERE year_month = p_year_month;

    INSERT INTO report_monthly_category
        (year_month, revenue_rank, category, order_lines, units, revenue_yuan, buyers)
    SELECT p_year_month,
           RANK() OVER (ORDER BY SUM(f.gross_amount) DESC),
           c.cid1_name_en, COUNT(*), SUM(f.quantity),
           ROUND(SUM(f.gross_amount), 0), COUNT(DISTINCT f.user_key)
    FROM fact_order_line f
    JOIN dim_item     i ON i.item_key     = f.item_key
    JOIN dim_category c ON c.category_key = i.category_key
    WHERE f.year_month = p_year_month
      AND c.category_key <> 0
    GROUP BY c.cid1_name_en
    HAVING SUM(f.gross_amount) >= p_min_revenue;
END;
/
