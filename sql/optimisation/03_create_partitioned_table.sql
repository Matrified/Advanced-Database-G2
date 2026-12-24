-- 03_create_partitioned_table.sql  (Task 5, stage "partitions only")
-- Column-store copy of the fact table, RANGE partitioned by year_month (13 real
-- months in the data, 201802..201902, plus a catch-all partition).
-- No index is created here, so this stage measures partition pruning alone.
DROP TABLE IF EXISTS fact_order_line_part;

CREATE TABLE fact_order_line_part (
    date_key     INT NOT NULL,
    time_key     SMALLINT NOT NULL,
    user_key     INT NOT NULL,
    item_key     INT NOT NULL,
    quantity     INT NOT NULL,
    unit_price   NUMERIC(10,2),
    gross_amount NUMERIC(14,2),
    year_month   INT NOT NULL
) WITH (ORIENTATION = COLUMN)
PARTITION BY RANGE (year_month) (
    PARTITION p201802 VALUES LESS THAN (201803),
    PARTITION p201803 VALUES LESS THAN (201804),
    PARTITION p201804 VALUES LESS THAN (201805),
    PARTITION p201805 VALUES LESS THAN (201806),
    PARTITION p201806 VALUES LESS THAN (201807),
    PARTITION p201807 VALUES LESS THAN (201808),
    PARTITION p201808 VALUES LESS THAN (201809),
    PARTITION p201809 VALUES LESS THAN (201810),
    PARTITION p201810 VALUES LESS THAN (201811),
    PARTITION p201811 VALUES LESS THAN (201812),
    PARTITION p201812 VALUES LESS THAN (201901),
    PARTITION p201901 VALUES LESS THAN (201902),
    PARTITION p201902 VALUES LESS THAN (201903),
    PARTITION p_future VALUES LESS THAN (MAXVALUE)
);

INSERT INTO fact_order_line_part
SELECT date_key, time_key, user_key, item_key, quantity, unit_price, gross_amount, year_month
FROM fact_order_line;

-- Row count per partition
SELECT year_month, COUNT(*) AS rows_per_month
FROM fact_order_line_part
GROUP BY year_month
ORDER BY year_month;
