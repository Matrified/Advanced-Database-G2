-- Staging tables: where the source files land before they are cleaned.
-- Row-store, because rows are written once, checked, and copied on.

-- The order file exactly as it arrived. Every column is text, so a bad value
-- can be loaded, looked at and logged instead of stopping the load.
CREATE TABLE stg_order_raw (
    source_line   INT,            -- line number in the file user_order
    user_id       TEXT,
    item_id       TEXT,
    quantity      TEXT,
    order_time    TEXT,
    order_date    TEXT,
    is_simulated  BOOLEAN DEFAULT FALSE   -- TRUE for the five test rows we added
);

-- Orders after cleaning, with proper types.
CREATE TABLE stg_order (
    order_line_no   INT PRIMARY KEY,      -- same number as source_line
    user_id         INT,
    item_id         BIGINT,
    quantity        INT,
    order_datetime  TIMESTAMP
);

CREATE TABLE stg_user (
    user_id    INT PRIMARY KEY,
    gender     SMALLINT,
    age_range  VARCHAR(10)
);

CREATE TABLE stg_item (
    item_id     BIGINT PRIMARY KEY,
    cid1        INT,
    cid2        INT,
    cid3        INT,
    cid1_name   VARCHAR(100),
    cid2_name   VARCHAR(100),
    cid3_name   VARCHAR(100),
    brand_code  VARCHAR(20),
    price       NUMERIC(10,2),
    item_name   TEXT,
    seg_name    TEXT
);

-- Error log: rows we refused.
CREATE TABLE etl_reject_log (
    reject_id    SERIAL PRIMARY KEY,
    source_file  VARCHAR(20),
    source_line  INT,
    record_key   VARCHAR(80),
    issue_code   VARCHAR(40),
    action       VARCHAR(30),
    raw_value    TEXT,
    logged_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Error log: rows we repaired or kept with a gap.
CREATE TABLE etl_fix_log (
    fix_id       SERIAL PRIMARY KEY,
    source_file  VARCHAR(20),
    source_line  INT,
    record_key   VARCHAR(80),
    issue_code   VARCHAR(40),
    action       VARCHAR(30),
    raw_value    TEXT,
    logged_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
