-- Task 4.8: the same rows in three storage engines.
-- Amounts are DOUBLE PRECISION in all three, because SUM on NUMERIC fails in
-- MOT on this build ("value overflows numeric format").
CREATE TABLE fact_order_line_row (
    order_line_no INT NOT NULL PRIMARY KEY, date_key INT NOT NULL, time_key SMALLINT NOT NULL,
    user_key INT NOT NULL, item_key INT NOT NULL, quantity INT NOT NULL,
    unit_price DOUBLE PRECISION, gross_amount DOUBLE PRECISION, year_month INT NOT NULL
) WITH (ORIENTATION = ROW);

CREATE TABLE fact_order_line_col (
    order_line_no INT NOT NULL PRIMARY KEY, date_key INT NOT NULL, time_key SMALLINT NOT NULL,
    user_key INT NOT NULL, item_key INT NOT NULL, quantity INT NOT NULL,
    unit_price DOUBLE PRECISION, gross_amount DOUBLE PRECISION, year_month INT NOT NULL
) WITH (ORIENTATION = COLUMN);

CREATE FOREIGN TABLE fact_order_line_mot (
    order_line_no INT NOT NULL PRIMARY KEY, date_key INT NOT NULL, time_key SMALLINT NOT NULL,
    user_key INT NOT NULL, item_key INT NOT NULL, quantity INT NOT NULL,
    unit_price DOUBLE PRECISION, gross_amount DOUBLE PRECISION, year_month INT NOT NULL
) SERVER mot_server;

INSERT INTO fact_order_line_row SELECT * FROM fact_order_line ORDER BY order_line_no;
INSERT INTO fact_order_line_col SELECT * FROM fact_order_line ORDER BY order_line_no;
INSERT INTO fact_order_line_mot SELECT * FROM fact_order_line ORDER BY order_line_no;

ANALYZE fact_order_line_row;
ANALYZE fact_order_line_col;
ANALYZE fact_order_line_mot;

SELECT 'row' AS engine, COUNT(*) AS row_count FROM fact_order_line_row
UNION ALL SELECT 'column', COUNT(*) FROM fact_order_line_col;
SELECT 'MOT' AS engine, COUNT(*) AS row_count FROM fact_order_line_mot;
