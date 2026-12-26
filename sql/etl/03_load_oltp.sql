-- Load the 3NF tables from staging, parents before children.
INSERT INTO oltp_user SELECT user_id, gender, age_range FROM stg_user;

-- Category -1 holds the ordered items that have no record in item_info.
INSERT INTO oltp_category_level1 VALUES (-1, 'Unknown', 'Unknown');
INSERT INTO oltp_category_level2 VALUES (-1, 'Unknown', -1);
INSERT INTO oltp_category_level3 VALUES (-1, 'Unknown', -1);

INSERT INTO oltp_category_level1 (cid1, cid1_name) SELECT DISTINCT cid1, cid1_name FROM stg_item;
INSERT INTO oltp_category_level2 SELECT DISTINCT cid2, cid2_name, cid1 FROM stg_item;
INSERT INTO oltp_category_level3 SELECT DISTINCT cid3, cid3_name, cid2 FROM stg_item;

-- English names for the top level. The dataset has Chinese names only.
UPDATE oltp_category_level1 c
SET cid1_name_en = t.name_en
FROM (VALUES
    (1320,  'Food & Drinks'),        (1319,  'Mother & Baby'),       (15901, 'Cleaning & Paper'),
    (670,   'Computers & Office'),   (16750, 'Personal Care'),       (1713,  'Books'),
    (737,   'Home Appliances'),      (1315,  'Clothing'),            (12218, 'Fresh Food'),
    (1316,  'Beauty'),               (9987,  'Mobile Phones'),       (9192,  'Health Care'),
    (1318,  'Sports & Outdoors'),    (6196,  'Kitchenware'),         (9855,  'Home Improvement'),
    (6728,  'Car Supplies'),         (1620,  'Household Goods'),     (652,   'Digital Devices'),
    (6233,  'Toys & Instruments'),   (15248, 'Home Textiles'),       (12259, 'Alcohol'),
    (6994,  'Pet Supplies'),         (11729, 'Shoes'),               (1672,  'Gifts'),
    (17329, 'Bags & Leather'),       (9847,  'Furniture'),           (12473, 'Farm & Garden'),
    (6144,  'Jewellery'),            (5025,  'Watches & Clocks'),    (13314, 'Prescription Drugs'),
    (13765, 'Second-hand Goods'),    (4053,  'Culture & Education'), (13887, 'Stamps & Coins'),
    (14065, 'Industrial Supplies'),  (13678, 'Training Courses'),    (4051,  'Music'),
    (4052,  'Film & TV'),            (4938,  'Local Services'),      (12379, 'Vehicles'),
    (9259,  'Test Category')
) AS t (cid1, name_en)
WHERE c.cid1 = t.cid1;

INSERT INTO oltp_item SELECT item_id, item_name, brand_code, price, cid3 FROM stg_item;

INSERT INTO oltp_item (item_id, item_name, cid3)
SELECT DISTINCT s.item_id, 'Unknown item', -1
FROM stg_order s
LEFT JOIN stg_item i ON i.item_id = s.item_id
WHERE i.item_id IS NULL;

INSERT INTO oltp_basket SELECT DISTINCT user_id, order_datetime FROM stg_order;
INSERT INTO oltp_basket_line SELECT user_id, order_datetime, item_id, quantity FROM stg_order;

SELECT 'oltp_user' AS table_name, COUNT(*) AS row_count FROM oltp_user
UNION ALL SELECT 'oltp_category_level1', COUNT(*) FROM oltp_category_level1
UNION ALL SELECT 'oltp_category_level2', COUNT(*) FROM oltp_category_level2
UNION ALL SELECT 'oltp_category_level3', COUNT(*) FROM oltp_category_level3
UNION ALL SELECT 'oltp_item', COUNT(*) FROM oltp_item
UNION ALL SELECT 'oltp_basket', COUNT(*) FROM oltp_basket
UNION ALL SELECT 'oltp_basket_line', COUNT(*) FROM oltp_basket_line;
