-- The operational (OLTP) design in third normal form.
-- The source file has no order number, so an order is one user at one time.
CREATE TABLE oltp_user (
    user_id    INT PRIMARY KEY,
    gender     SMALLINT NOT NULL,        -- 0 or 1; the source does not say which is which
    age_range  VARCHAR(10) NOT NULL
);

-- Three category tables instead of one: each name depends only on its own id.
CREATE TABLE oltp_category_level1 (
    cid1          INT PRIMARY KEY,
    cid1_name     VARCHAR(100) NOT NULL,
    cid1_name_en  VARCHAR(40)            -- our own English translation
);

CREATE TABLE oltp_category_level2 (
    cid2       INT PRIMARY KEY,
    cid2_name  VARCHAR(100) NOT NULL,
    cid1       INT NOT NULL REFERENCES oltp_category_level1 (cid1)
);

CREATE TABLE oltp_category_level3 (
    cid3       INT PRIMARY KEY,
    cid3_name  VARCHAR(100) NOT NULL,
    cid2       INT NOT NULL REFERENCES oltp_category_level2 (cid2)
);

CREATE TABLE oltp_item (
    item_id     BIGINT PRIMARY KEY,
    item_name   TEXT,
    brand_code  VARCHAR(20),
    price       NUMERIC(10,2),           -- listed price in yuan, empty if the source has none
    cid3        INT NOT NULL REFERENCES oltp_category_level3 (cid3)
);

CREATE TABLE oltp_basket (
    user_id          INT NOT NULL REFERENCES oltp_user (user_id),
    basket_datetime  TIMESTAMP NOT NULL,
    PRIMARY KEY (user_id, basket_datetime)
);

-- Associative entity: one basket has many items, one item is in many baskets.
CREATE TABLE oltp_basket_line (
    user_id          INT NOT NULL,
    basket_datetime  TIMESTAMP NOT NULL,
    item_id          BIGINT NOT NULL REFERENCES oltp_item (item_id),
    quantity         INT NOT NULL CHECK (quantity > 0),
    PRIMARY KEY (user_id, basket_datetime, item_id),
    FOREIGN KEY (user_id, basket_datetime) REFERENCES oltp_basket (user_id, basket_datetime)
);
