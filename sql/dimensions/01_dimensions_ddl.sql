-- 01_dimensions_ddl.sql
-- Column-store dimension tables (Task 2 deliverable, WITH (ORIENTATION = COLUMN)).
-- Every dimension has a surrogate key (except dim_date: the smart key YYYYMMDD is the key,
-- stated in the report; dim_time: hour 0-23 is the key).
DROP TABLE IF EXISTS dim_date;
DROP TABLE IF EXISTS dim_time;
DROP TABLE IF EXISTS dim_user;
DROP TABLE IF EXISTS dim_category;
DROP TABLE IF EXISTS dim_item;

-- 1. Date dimension: 2018-02-18 .. 2019-02-18, China public holidays
CREATE TABLE dim_date (
    date_key      INT NOT NULL PRIMARY KEY,
    full_date     DATE NOT NULL,
    day_of_week   SMALLINT,
    day_name      VARCHAR(10),
    day_of_month  SMALLINT,
    month_number  SMALLINT,
    month_name    VARCHAR(12),
    quarter       SMALLINT,
    year          SMALLINT,
    week_of_year  SMALLINT,
    year_month    INT,
    is_weekend    BOOLEAN,
    is_holiday    BOOLEAN,
    holiday_name  VARCHAR(60)
) WITH (ORIENTATION = COLUMN);

-- 2. Time of day dimension (hour)
CREATE TABLE dim_time (
    time_key       SMALLINT NOT NULL PRIMARY KEY,
    hour_24        SMALLINT,
    hour_label     VARCHAR(5),      -- '00:00' .. '23:00'
    period_of_day  VARCHAR(12),     -- Night / Morning / Afternoon / Evening
    is_evening_peak BOOLEAN
) WITH (ORIENTATION = COLUMN);

-- 3. User dimension (surrogate key user_key; natural key user_id kept for traceability)
CREATE TABLE dim_user (
    user_key    INT NOT NULL PRIMARY KEY,
    user_id     INT,
    gender_desc VARCHAR(20),
    age_range   VARCHAR(10),
    age_band    VARCHAR(20)         -- Young (16-25) / Adult (26-40) / Middle (41-55) / Senior (56+)
) WITH (ORIENTATION = COLUMN);

-- 4. Category dimension (3 levels of the JD catalogue)
CREATE TABLE dim_category (
    category_key INT NOT NULL PRIMARY KEY,
    cid1         INT,
    cid1_name    VARCHAR(100),
    cid2         INT,
    cid2_name    VARCHAR(100),
    cid3         INT,
    cid3_name    VARCHAR(100)
) WITH (ORIENTATION = COLUMN);

-- 5. Item dimension (surrogate key item_key; snowflakes to dim_category)
CREATE TABLE dim_item (
    item_key     INT NOT NULL PRIMARY KEY,
    item_id      BIGINT,
    item_name    TEXT,
    brand_code   VARCHAR(20),
    listed_price NUMERIC(10,2),
    price_band   VARCHAR(10),       -- Low / Medium / High / Premium / Unknown
    category_key INT NOT NULL,      -- 0 = Unknown category member
    cid3         INT
) WITH (ORIENTATION = COLUMN);
