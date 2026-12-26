-- Fact table, column-store.
-- One row = one item line in one user's order at one time.
CREATE TABLE fact_order_line (
    order_line_no  INT NOT NULL PRIMARY KEY,   -- line number in the source file, identifies the row
    date_key       INT NOT NULL,               -- link to dim_date
    time_key       SMALLINT NOT NULL,          -- link to dim_time
    user_key       INT NOT NULL,               -- link to dim_user
    item_key       INT NOT NULL,               -- link to dim_item
    quantity       INT NOT NULL,
    unit_price     NUMERIC(10,2),              -- listed price in yuan, empty if unknown
    gross_amount   NUMERIC(14,2),              -- quantity x unit_price
    year_month     INT NOT NULL                -- YYYYMM, used for partitions in Task 5
) WITH (ORIENTATION = COLUMN);
