-- Task 5: four versions of the fact table with the same rows.
-- Each one is called fact_order_line and lives in its own schema, so the
-- Task 4.4 query can run on all four without changing a single word:
--     SET search_path = t5_part, public;
CREATE SCHEMA t5_plain;
CREATE SCHEMA t5_index;
CREATE SCHEMA t5_part;
CREATE SCHEMA t5_both;

-- 1. Before: no index, no partitions.
CREATE TABLE t5_plain.fact_order_line (
    order_line_no INT NOT NULL, date_key INT NOT NULL, time_key SMALLINT NOT NULL,
    user_key INT NOT NULL, item_key INT NOT NULL, quantity INT NOT NULL,
    unit_price NUMERIC(10,2), gross_amount NUMERIC(14,2), year_month INT NOT NULL
) WITH (ORIENTATION = COLUMN);

-- 2. Indexes only: the filter column and the two join columns.
CREATE TABLE t5_index.fact_order_line (LIKE t5_plain.fact_order_line)
WITH (ORIENTATION = COLUMN);

-- 3. Partitions only: one partition for each month.
CREATE TABLE t5_part.fact_order_line (
    order_line_no INT NOT NULL, date_key INT NOT NULL, time_key SMALLINT NOT NULL,
    user_key INT NOT NULL, item_key INT NOT NULL, quantity INT NOT NULL,
    unit_price NUMERIC(10,2), gross_amount NUMERIC(14,2), year_month INT NOT NULL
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
    PARTITION p201902 VALUES LESS THAN (201903)
);

-- 4. Both.
CREATE TABLE t5_both.fact_order_line (LIKE t5_part.fact_order_line INCLUDING PARTITION)
WITH (ORIENTATION = COLUMN);

INSERT INTO t5_plain.fact_order_line SELECT * FROM public.fact_order_line ORDER BY order_line_no;
INSERT INTO t5_index.fact_order_line SELECT * FROM public.fact_order_line ORDER BY order_line_no;
INSERT INTO t5_part.fact_order_line  SELECT * FROM public.fact_order_line ORDER BY order_line_no;
INSERT INTO t5_both.fact_order_line  SELECT * FROM public.fact_order_line ORDER BY order_line_no;

CREATE INDEX idx_fact_month ON t5_index.fact_order_line (year_month);
CREATE INDEX idx_fact_date  ON t5_index.fact_order_line (date_key);
CREATE INDEX idx_fact_item  ON t5_index.fact_order_line (item_key);

CREATE INDEX idx_fact_month ON t5_both.fact_order_line (year_month) LOCAL;
CREATE INDEX idx_fact_date  ON t5_both.fact_order_line (date_key) LOCAL;
CREATE INDEX idx_fact_item  ON t5_both.fact_order_line (item_key) LOCAL;

-- Without fresh statistics the planner guesses the row counts and picks a slow plan.
ANALYZE t5_plain.fact_order_line;
ANALYZE t5_index.fact_order_line;
ANALYZE t5_part.fact_order_line;
ANALYZE t5_both.fact_order_line;

GRANT USAGE ON SCHEMA t5_plain, t5_index, t5_part, t5_both TO student;
GRANT SELECT ON ALL TABLES IN SCHEMA t5_plain TO student;
GRANT SELECT ON ALL TABLES IN SCHEMA t5_index TO student;
GRANT SELECT ON ALL TABLES IN SCHEMA t5_part TO student;
GRANT SELECT ON ALL TABLES IN SCHEMA t5_both TO student;

SELECT 't5_plain' AS version, COUNT(*) AS row_count FROM t5_plain.fact_order_line
UNION ALL SELECT 't5_index', COUNT(*) FROM t5_index.fact_order_line
UNION ALL SELECT 't5_part',  COUNT(*) FROM t5_part.fact_order_line
UNION ALL SELECT 't5_both',  COUNT(*) FROM t5_both.fact_order_line;
