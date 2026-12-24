-- 02_create_mot_table.sql  (Task 4.8 MOT copy)
-- Memory-optimised table (MOT) with the same schema and the same real rows as the
-- row-store and column-store copies. Amounts are DOUBLE PRECISION (MOT numeric
-- aggregate limitation, see 01_create_row_table.sql).
DROP FOREIGN TABLE IF EXISTS fact_order_line_mot;

CREATE FOREIGN TABLE fact_order_line_mot (
    date_key     INT NOT NULL,
    time_key     SMALLINT NOT NULL,
    user_key     INT NOT NULL,
    item_key     INT NOT NULL,
    quantity     INT NOT NULL,
    unit_price   DOUBLE PRECISION,
    gross_amount DOUBLE PRECISION,
    year_month   INT NOT NULL
) SERVER mot_server;

INSERT INTO fact_order_line_mot
SELECT date_key, time_key, user_key, item_key, quantity, unit_price, gross_amount, year_month
FROM fact_order_line;

SELECT 'fact_order_line_mot' AS table_name, COUNT(*) AS rows FROM fact_order_line_mot;
