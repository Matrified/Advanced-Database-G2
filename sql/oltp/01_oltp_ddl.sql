-- 01_oltp_ddl.sql
-- 3NF / ER operational model for the JD.com order data (Task 1.3 ERD).
-- Row-store: this is the simulated OLTP side of the warehouse.
-- M:N relationship basket <-> item is resolved by oltp_basket_line (associative entity).
DROP TABLE IF EXISTS oltp_basket_line;
DROP TABLE IF EXISTS oltp_basket;
DROP TABLE IF EXISTS oltp_item;
DROP TABLE IF EXISTS oltp_category;
DROP TABLE IF EXISTS oltp_user;

CREATE TABLE oltp_user (
    user_id    INT PRIMARY KEY,
    gender     SMALLINT NOT NULL,
    age_range  VARCHAR(10) NOT NULL
);

CREATE TABLE oltp_category (
    cid3       INT PRIMARY KEY,
    cid3_name  VARCHAR(100) NOT NULL,
    cid2       INT NOT NULL,
    cid2_name  VARCHAR(100) NOT NULL,
    cid1       INT NOT NULL,
    cid1_name  VARCHAR(100) NOT NULL
);

CREATE TABLE oltp_item (
    item_id    BIGINT PRIMARY KEY,
    cid3       INT NOT NULL REFERENCES oltp_category(cid3),
    brand_code VARCHAR(20),
    price      NUMERIC(10,2),
    item_name  TEXT,
    seg_name   TEXT
);

-- A basket is one user at one timestamp (the source data has no order ID).
CREATE TABLE oltp_basket (
    user_id         INT NOT NULL REFERENCES oltp_user(user_id),
    basket_datetime TIMESTAMP NOT NULL,
    PRIMARY KEY (user_id, basket_datetime)
);

CREATE TABLE oltp_basket_line (
    user_id         INT NOT NULL,
    basket_datetime TIMESTAMP NOT NULL,
    item_id         BIGINT NOT NULL REFERENCES oltp_item(item_id),
    quantity        INT NOT NULL CHECK (quantity > 0),
    PRIMARY KEY (user_id, basket_datetime, item_id),
    FOREIGN KEY (user_id, basket_datetime) REFERENCES oltp_basket(user_id, basket_datetime)
);
