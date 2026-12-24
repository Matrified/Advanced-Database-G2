-- 01_fact_ddl.sql
-- Fact table for the selected business process: sales order capture.
-- Grain: one row = one item bought by one user in one basket (one JD user_order row).
DROP TABLE IF EXISTS fact_order_line;

CREATE TABLE fact_order_line (
    date_key     INT NOT NULL,           -- FK dim_date
    time_key     SMALLINT NOT NULL,      -- FK dim_time
    user_key     INT NOT NULL,           -- FK dim_user
    item_key     INT NOT NULL,           -- FK dim_item (0 = Unknown item)
    quantity     INT NOT NULL,           -- units bought (additive)
    unit_price   NUMERIC(10,2),          -- listed item price in CNY (non-additive)
    gross_amount NUMERIC(14,2),          -- quantity * listed price (additive, NULL if price unknown)
    year_month   INT NOT NULL            -- YYYYMM, partition key for the Task 5 copy
) WITH (ORIENTATION = COLUMN);
