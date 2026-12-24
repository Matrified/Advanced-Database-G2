-- 01_create_row_table.sql  (Task 4.8 row-store and column-store copies)
-- Reason for DOUBLE PRECISION amounts: on openGauss 7.0.0-RC3 the MOT engine raised
-- "value overflows numeric format" for SUM/MAX/AVG/CAST on NUMERIC columns
-- (verified 24 Dec 2026). To keep the three engines strictly comparable, all three
-- benchmark tables use the same schema: REAL amounts stored as DOUBLE PRECISION.
DROP TABLE IF EXISTS fact_order_line_row;
DROP TABLE IF EXISTS fact_order_line_col;

CREATE TABLE fact_order_line_row (
    date_key     INT NOT NULL,
    time_key     SMALLINT NOT NULL,
    user_key     INT NOT NULL,
    item_key     INT NOT NULL,
    quantity     INT NOT NULL,
    unit_price   DOUBLE PRECISION,
    gross_amount DOUBLE PRECISION,
    year_month   INT NOT NULL
);

CREATE TABLE fact_order_line_col (
    date_key     INT NOT NULL,
    time_key     SMALLINT NOT NULL,
    user_key     INT NOT NULL,
    item_key     INT NOT NULL,
    quantity     INT NOT NULL,
    unit_price   DOUBLE PRECISION,
    gross_amount DOUBLE PRECISION,
    year_month   INT NOT NULL
) WITH (ORIENTATION = COLUMN);

INSERT INTO fact_order_line_row
SELECT date_key, time_key, user_key, item_key, quantity, unit_price, gross_amount, year_month
FROM fact_order_line;

INSERT INTO fact_order_line_col
SELECT date_key, time_key, user_key, item_key, quantity, unit_price, gross_amount, year_month
FROM fact_order_line;

SELECT 'fact_order_line_row' AS table_name, COUNT(*) AS rows FROM fact_order_line_row
UNION ALL
SELECT 'fact_order_line_col', COUNT(*) FROM fact_order_line_col;

SELECT relname, reloptions FROM pg_class WHERE relname IN ('fact_order_line_row', 'fact_order_line_col');
