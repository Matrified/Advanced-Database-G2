-- Dimension tables, column-store.
CREATE TABLE dim_date (
    date_key       INT NOT NULL PRIMARY KEY,   -- YYYYMMDD
    full_date      DATE NOT NULL,
    day_name       VARCHAR(10) NOT NULL,
    day_of_week    SMALLINT NOT NULL,          -- 1 = Monday
    day_of_month   SMALLINT NOT NULL,
    week_of_year   SMALLINT NOT NULL,
    month_number   SMALLINT NOT NULL,
    month_name     VARCHAR(10) NOT NULL,
    quarter        SMALLINT NOT NULL,
    year           SMALLINT NOT NULL,
    year_month     INT NOT NULL,               -- YYYYMM
    is_weekend     BOOLEAN NOT NULL,
    is_holiday     BOOLEAN NOT NULL,
    holiday_name   VARCHAR(30)
) WITH (ORIENTATION = COLUMN);

CREATE TABLE dim_time (
    time_key         SMALLINT NOT NULL PRIMARY KEY,   -- hour, 0 to 23
    hour_label       VARCHAR(5) NOT NULL,
    period_of_day    VARCHAR(10) NOT NULL,
    is_evening_peak  BOOLEAN NOT NULL                 -- 19:00 to 23:59
) WITH (ORIENTATION = COLUMN);

CREATE TABLE dim_user (
    user_key     INT NOT NULL PRIMARY KEY,
    user_id      INT NOT NULL,
    gender_code  SMALLINT NOT NULL,        -- 0 or 1; the source does not say which is which
    age_range    VARCHAR(10) NOT NULL,
    age_band     VARCHAR(20) NOT NULL
) WITH (ORIENTATION = COLUMN);

CREATE TABLE dim_category (
    category_key  INT NOT NULL PRIMARY KEY,    -- 0 = Unknown
    cid1          INT NOT NULL,
    cid1_name     VARCHAR(100) NOT NULL,
    cid1_name_en  VARCHAR(40) NOT NULL,
    cid2          INT NOT NULL,
    cid2_name     VARCHAR(100) NOT NULL,
    cid3          INT NOT NULL,
    cid3_name     VARCHAR(100) NOT NULL
) WITH (ORIENTATION = COLUMN);

CREATE TABLE dim_item (
    item_key      INT NOT NULL PRIMARY KEY,    -- 0 = Unknown
    item_id       BIGINT NOT NULL,
    item_name     TEXT,
    brand_code    VARCHAR(20),
    listed_price  NUMERIC(10,2),
    price_band    VARCHAR(10) NOT NULL,
    category_key  INT NOT NULL                 -- link to dim_category
) WITH (ORIENTATION = COLUMN);
