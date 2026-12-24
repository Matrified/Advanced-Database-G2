-- 01_staging_ddl.sql
-- Staging tables hold the cleaned CSV rows (real JD.com records only).
-- Row-store is fine for staging: it is a landing area, not an analytical table.
DROP TABLE IF EXISTS stg_user;
DROP TABLE IF EXISTS stg_order;
DROP TABLE IF EXISTS stg_item;
DROP TABLE IF EXISTS etl_reject_log;
DROP TABLE IF EXISTS etl_fix_log;

CREATE TABLE stg_user (
    user_id    INT,
    gender     SMALLINT,
    age_range  VARCHAR(10)
);

CREATE TABLE stg_order (
    user_id        INT,
    item_id        BIGINT,
    quantity       INT,
    order_datetime TIMESTAMP,
    order_date     DATE,
    order_hour     SMALLINT,
    src_line       INT          -- line number in the raw user_order file (traceability)
);

CREATE TABLE stg_item (
    item_id    BIGINT,
    cid1       INT,
    cid2       INT,
    cid3       INT,
    cid1_name  VARCHAR(100),
    cid2_name  VARCHAR(100),
    cid3_name  VARCHAR(100),
    brand_code VARCHAR(20),
    price      NUMERIC(10,2),   -- listed price in CNY; NULL when the raw price is empty
    item_name  TEXT,
    seg_name   TEXT
);

-- Error logging mechanism (Task 3.2): rejected rows and fixed rows are recorded here
CREATE TABLE etl_reject_log (
    reject_id   SERIAL PRIMARY KEY,
    source_file VARCHAR(20),
    source_line INT,
    record_key  VARCHAR(80),
    issue_code  VARCHAR(40),
    action      VARCHAR(20),
    raw_value   TEXT,
    logged_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE etl_fix_log (
    fix_id      SERIAL PRIMARY KEY,
    source_file VARCHAR(20),
    source_line INT,
    record_key  VARCHAR(80),
    issue_code  VARCHAR(40),
    action      VARCHAR(30),
    raw_value   TEXT,
    logged_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
