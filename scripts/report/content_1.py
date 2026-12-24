"""Report content: Tasks 1, 2 and 3."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIGS = ROOT / "report" / "figures"


def task1(b):
    b.h1("Task 1: Case Study Selection and 3NF/ER Modeling [16 marks]")
    b.p("This assignment uses the JD.com e-commerce dataset released by the JD Data Science Lab for "
        "the IJCAI 2019 paper \"HGAT: Hierarchical Graph Attention Network for Fake News Detection\" "
        "(Chen et al., 2019). The data is real JD.com user behaviour, anonymised and published for "
        "research use only. No synthetic business record is added in this project.", italic=True)

    # ---------------- 1.1 ----------------
    b.h2("1.1 Case Study Selection [3 marks]")
    b.h3("Dataset description")
    b.p("The dataset comes from JD.com (JD Data Science Lab), one of the largest online retailers in "
        "China. It contains a random sample of 100,000 users and their behaviour from 18 February 2018 "
        "to 18 February 2019 (366 days). The source has four text files. The user file has 100,000 rows "
        "with a user id, gender and age range. The order file (user_order) has 1,458,498 rows with the "
        "user id, item id, quantity, order datetime and order date. The click file (user_click) has "
        "52,983,323 rows with the user id, item id, click datetime and click date. The item file "
        "(item_info) has 6,882,866 lines with the item id, three category levels (ids and Chinese names), "
        "brand code, listed price, item title and item segment. Item titles and category names are in "
        "Chinese; the original names are kept in the warehouse. The identifiers are anonymised by the "
        "provider, and a basket is identified by the user and the timestamp because the source has no "
        "order id.")
    b.h3("Justification: data-intensive and OLAP suitability")
    b.p("The data is data-intensive: 1.46 million order lines, 53 million click records and 6.9 million "
        "item records are far more than a spreadsheet can scan, and the largest table has 52,983,323 rows. "
        "The workload is OLAP: managers do not fetch one order; they scan millions of rows to compare "
        "monthly revenue by category, buyer segments, price bands and holiday demand. Such queries read a "
        "few columns from many rows and aggregate them, which fits a column-store warehouse (openGauss "
        "ORIENTATION = COLUMN) much better than a row-store OLTP table. The source also supports a clean "
        "star schema: one sales fact (quantity, listed price, amount) with five dimensions (date, time, "
        "user, item, category), which is more than the four dimensions required.")
    b.h3("Data source and link")
    b.bullets([
        ("Dataset: ", "JD.com IJCAI 2019 user behaviour data (100,000 users, 18 Feb 2018 - 18 Feb 2019)."),
        ("GitHub (download): ", "https://github.com/guyulongcs/IJCAI2019_HGAT"),
        ("Paper: ", "Chen, L. et al. (2019) \"HGAT: Hierarchical Graph Attention Network for Fake News "
                    "Detection\", IJCAI 2019. https://www.ijcai.org/proceedings/2019/293"),
        ("Licence: ", "research purpose only (stated in the dataset Readme); the zip SHA-256 is stored in "
                      "data/metadata/sha256_zip.txt."),
        ("Star schema: ", "yes - fact_order_line with dim_date, dim_time, dim_user, dim_item and dim_category "
                          "(5 dimensions)."),
    ])

    # ---------------- 1.2 ----------------
    b.h2("1.2 Business Process Identification [5 marks]")
    b.p("Four OLTP business processes were identified in the JD.com source data. Each process has its own "
        "events, data and management decisions. Process 1 is selected for the data warehouse in Task 2.")
    b.table(
        ["Business process", "Description", "Data captured (source columns)", "Managerial decision supported"],
        [
            ["1. Sales order capture (selected)",
             "A customer puts one or more items in a basket and places the order at one time.",
             "user_order: user_id, item_id, count (quantity), datetime, dt; item_info: price, cid1-cid3",
             "Which categories earn the most revenue each month; when to run promotions; how much stock to plan."],
            ["2. Product catalogue management",
             "Items are listed in a three-level catalogue with a brand, listed price and segment.",
             "item_info: item_id, cid1-cid3 ids and names, brand_code, price, item_name, seg_name",
             "Which price bands and brands to expand or delist; category assortment planning."],
            ["3. Customer profile management",
             "A user registers with gender and age range; the profile is used for marketing segments.",
             "user: user_id, gender, age_range",
             "Which customer segments to target; how demand differs by gender and age band."],
            ["4. Customer browsing (clickstream)",
             "A user clicks an item page; clicks are recorded with a timestamp.",
             "user_click: user_id, item_id, datetime, dt (52,983,323 rows)",
             "Which items attract attention before purchase; demand forecasting and recommendation."],
        ],
        widths=[1.15, 1.55, 1.85, 1.75], font=8.0,
        caption="OLTP business processes in the JD.com dataset")
    b.p("Process 1 (sales order capture) is chosen for the warehouse. It creates the measures managers "
        "use most (units and revenue), it connects all dimensions (date, time, user, item, category), and "
        "its data quality is manageable. The clickstream is the largest source but it belongs to a second "
        "fact (browsing) and is kept as a possible extension.")

    # ---------------- 1.3 ----------------
    b.h2("1.3 ERD/3NF Model & Conceptual Schema [8 marks]")
    b.h3("Brainstorming (hand-drawn)")
    b.shot("S02_task1_initial_brainstorm.png",
           "Hand-drawn brainstorming ERD made by the group before the final model", width=5.6)
    b.h3("Operational 3NF model (ERD)")
    b.p("The operational model was built in third normal form with five entity tables. The many-to-many "
        "relationship between a basket and an item is resolved by the associative entity "
        "oltp_basket_line, which carries the quantity and has a composite primary key.")
    b.fig_landscape(FIGS / "fig_erd_3nf.png",
          "3NF operational ERD in crow's foot notation (PK = primary key, FK = foreign key). "
          "Source: sql/oltp/01_oltp_ddl.sql", width=6.4)
    b.table(
        ["Entity", "Primary key", "Other attributes", "Role"],
        [
            ["oltp_user", "user_id", "gender, age_range", "Customer profile"],
            ["oltp_category", "cid3", "cid3_name, cid2, cid2_name, cid1, cid1_name", "Three-level JD catalogue"],
            ["oltp_item", "item_id", "cid3 (FK), brand_code, price, item_name, seg_name", "Product master data"],
            ["oltp_basket", "user_id + basket_datetime", "-", "One user at one timestamp (the source has no order id)"],
            ["oltp_basket_line", "user_id + basket_datetime + item_id", "quantity", "Associative entity: basket-item M:N, carries the measure"],
        ],
        widths=[0.95, 1.15, 2.1, 2.1], font=8.0,
        caption="Entities of the 3NF operational model")
    b.h3("Design change and reason")
    b.p("The first draft kept item_name, cid1_name, cid2_name, cid3_name and price inside the order line, "
        "because they arrive in the same source extract. The draft failed 1NF and 2NF: a basket line with "
        "three items repeated the same basket columns, and the item description depended on item_id only, "
        "not on the whole key. We moved item data into oltp_item, category names into oltp_category and "
        "the order quantity into oltp_basket_line. This removes repeating groups and update anomalies: a "
        "price or category name is stored once, and changing it does not touch 1.46 million order rows. "
        "We also added the surrogate keys user_key and item_key in the warehouse because natural ids are "
        "large and appear in several source files.")
    b.h3("Normalization justification")
    b.bullets([
        ("1NF: ", "every attribute holds one atomic value. The three-level catalogue is split into columns "
                  "cid1, cid2, cid3 with separate names; no column holds a list of items."),
        ("2NF: ", "in oltp_basket_line the primary key is (user_id, basket_datetime, item_id); quantity "
                  "depends on the whole key. There is no separate line number that would make quantity "
                  "depend on part of the key."),
        ("3NF: ", "no non-key column depends on another non-key column. item_name, brand_code and price "
                  "belong to oltp_item (key item_id); cid3_name, cid2_name and cid1_name belong to "
                  "oltp_category (key cid3). In oltp_item, cid3 is a foreign key to the category, so "
                  "category names are not repeated for every item."),
    ])
    b.h3("Star schema for the data warehouse")
    b.p("For OLAP the normalised model is transformed into a star schema: one central fact table, "
        "fact_order_line, with five denormalised dimensions. The grain of the fact is one item bought by "
        "one user in one basket (one JD user_order row). The date and time of the basket are split into "
        "dim_date and dim_time, the user and item natural ids are replaced by surrogate keys, and "
        "dim_item keeps a reference to dim_category (a small snowflake that avoids repeating category "
        "names in every item row).")
    b.fig_landscape(FIGS / "fig_star_schema.png",
          "Star schema of the data warehouse: fact_order_line and five column-store dimensions "
          "(dim_category is a snowflake of dim_item)", width=6.4)


def task2(b):
    b.h1("Task 2: Dimensional Model Design [21 marks]")

    # ---------------- 2.1 ----------------
    b.h2("2.1 Business Process Selection [3 marks]")
    b.rich([("Selected business process: ", {"bold": True}),
            ("Sales order capture (one order line = one item bought by one user in one basket, from the "
             "JD.com user_order data).", {})])
    b.p("Most significant management decisions supported:")
    b.bullets([
        "Which top-level product categories and price bands earn the most revenue each month, and which "
        "need more stock or a wider product range.",
        "How demand changes around Chinese public holidays (for example the Dragon Boat Festival and the "
        "November 11 sale), so that promotions and delivery capacity are planned in time.",
        "Which customer segments (gender, age band) and which items are the best sellers, so that "
        "marketing and assortment decisions use real numbers.",
    ])
    b.p("Why this process is chosen over the other processes: it creates the core measures (units, "
        "listed price, gross amount) and links all five dimensions. Product catalogue management has no "
        "measure of its own, customer profile management has only 100,000 rows with no transaction, and "
        "the clickstream (52.98 million rows) records interest, not sales. Order capture therefore gives "
        "the richest star schema for OLAP.")
    b.p("Performance measurements stakeholders need:")
    b.bullets([
        "Revenue per category per month (SUM of gross_amount), month-over-month growth and rank.",
        "Units sold, order lines and number of distinct buyers per category, item or price band.",
        "Average listed price and average units per order line; share of high-value (Invest) categories.",
        "Daily order volume on holidays compared with weekdays and weekends.",
    ])

    # ---------------- 2.2 ----------------
    b.h2("2.2 Declare the Grain [3 marks]")
    b.rich([("One row in fact_order_line represents: ", {"bold": True}),
            ("one item bought by one user in one basket (one JD user_order record, identified by user_id, "
             "basket datetime and item_id).", {})])
    b.p("What would be lost if the data were aggregated to a higher level (one row per basket)?")
    b.p("At basket grain we would lose the item detail: which product, brand, category and listed price "
        "were bought. We could count baskets and buyers, but we could not report revenue by category or "
        "price band, and unit_price and quantity per item would no longer be available. The basket "
        "measure would also be harder to compare because baskets contain different numbers of items.")
    b.p("Example query that would return incorrect results at basket grain instead of line-item grain:")
    b.code("""-- Correct at line-item grain: revenue by category for Q4 2018
SELECT c.cid1_name, SUM(f.gross_amount) AS revenue_cny
FROM fact_order_line f
JOIN dim_item i     ON f.item_key = i.item_key
JOIN dim_category c ON i.category_key = c.category_key
JOIN dim_date d     ON f.date_key = d.date_key
WHERE d.year = 2018 AND d.quarter = 4
GROUP BY c.cid1_name;

-- At basket grain the category is not known (a basket mixes categories),
-- so the same SUM would either fail or count a whole basket value for every item.""")
    b.p("Row count at both grains (real data):")
    b.table(
        ["Grain", "Definition", "Rows", "Source"],
        [
            ["Line item (chosen)", "One item bought by one user in one basket", "1,458,161",
             "fact_order_line (logs/etl_verify.out)"],
            ["Basket (higher grain)", "One user at one timestamp", "790,148",
             "oltp_basket after duplicate removal"],
            ["Source order rows", "Raw JD user_order rows before cleaning", "1,458,498",
             "data/metadata/profile_jd.json"],
        ],
        widths=[1.2, 2.3, 1.0, 1.8], font=8.5,
        caption="Row counts at the line-item grain and at the basket grain")
    b.h3("Handwritten worksheet")
    b.shot("S05_task2_grain_worksheet.png",
           "Handwritten grain worksheet completed by the group (grain answer, lost detail, row counts)",
           width=5.6)

    # ---------------- 2.3 ----------------
    b.h2("2.3 Identify Four Dimensions and Attributes [8 marks]")
    b.h3("Date dimension (dim_date) [5 marks]")
    b.p("Full data period: 2018-02-18 to 2019-02-18 (366 days, date_key = YYYYMMDD). The table has 14 "
        "attributes: date_key, full_date, day_of_week, day_name, day_of_month, month_number, month_name, "
        "quarter, year, week_of_year, year_month, is_weekend, is_holiday and holiday_name.")
    b.rich([("Country / public holiday calendar used: ", {"bold": True}),
            ("China. The holiday dates are the official public holiday arrangements of the State Council "
             "of the People's Republic of China for 2018 and 2019 (the days offices and schools are "
             "closed), not only the festival dates. The calendar covers New Year's Day, Spring Festival, "
             "Qingming Festival, Labour Day, Dragon Boat Festival, Mid-Autumn Festival and National Day. "
             "In this data period dim_date has 31 holiday dates.", {})])
    b.p("Holiday verification query and output:")
    b.code("""SELECT date_key, full_date, day_name, quarter, holiday_name
FROM dim_date
WHERE is_holiday = TRUE
ORDER BY full_date;""")
    b.p("The query returns 31 rows (10 or more, as the rubric requires). Each holiday has a name; a "
        "holiday period has one row per calendar day. Examples of the output:")
    b.code(""" date_key |      full_date      | day_name  | quarter |         holiday_name
----------+---------------------+-----------+---------+-------------------------------
 20180218 | 2018-02-18 00:00:00 | Sunday    |       1 | Spring Festival (春节)
 20180219 | 2018-02-19 00:00:00 | Monday    |       1 | Spring Festival (春节)
 ...
 20180429 | 2018-04-29 00:00:00 | Sunday    |       2 | Labour Day (劳动节)
 20180618 | 2018-06-18 00:00:00 | Monday    |       2 | Dragon Boat Festival (端午节)
 20181001 | 2018-10-01 00:00:00 | Monday    |       4 | National Day (国庆节)
 20190204 | 2019-02-04 00:00:00 | Monday    |       1 | Spring Festival (春节)
(31 rows)""")
    b.shot("S04_task2_dim_date_holidays.png",
           "Output of SELECT * FROM dim_date WHERE is_holiday = TRUE (31 holiday rows)", width=6.2)
    b.p("Holiday distribution by quarter: Q1 = 12 holidays (Spring Festival 2018 at the start of the "
        "period, New Year's Day 2019, Spring Festival 2019), Q2 = 9 (Qingming, Labour Day, Dragon Boat), "
        "Q3 = 3 (Mid-Autumn), Q4 = 7 (National Day).")
    b.p("Holiday vs weekday transaction volume comparison (real order lines per day):")
    b.table(
        ["Day type", "Order lines per day", "Average lines per day", "Difference vs weekday"],
        [
            ["Public holiday (31 days)", "106,090", "3,422.3", "-14.5 %"],
            ["Ordinary weekday", "-", "4,003.6", "baseline"],
            ["Weekend (non-holiday)", "-", "4,119.2", "+2.9 %"],
        ],
        widths=[1.6, 1.5, 1.6, 1.5], font=8.5,
        caption="Order volume by day type in the data period (logs/task2_date_dimension.out)")
    b.p("Volume is lower on public holidays on average (-14.5 % against an ordinary weekday), because "
        "people travel and shops are closed. The days do not behave the same: the busiest holiday is "
        "2018-06-18 (Dragon Boat Festival), with 17,664 order lines, because it is the JD.com 618 "
        "shopping festival. A manager should therefore separate official days off from platform sale "
        "events, and plan stock and delivery for both.")
    b.shot("S06_task2_holiday_vs_weekday.png",
           "Holiday vs weekday vs weekend order volume comparison output", width=6.2)

    b.h3("Three additional dimensions [3 marks]")
    b.table(
        ["Dimension", "Surrogate key", "Attributes (min. 3)", "Why the attributes are useful for managers"],
        [
            ["dim_time (time of day)",
             "time_key (hour 0-23)",
             "hour_24, hour_label ('00:00'..'23:00'), period_of_day (Night/Morning/Afternoon/Evening), is_evening_peak",
             "Shows when customers order (morning vs evening peak), so flash sales and customer service shifts can be planned."],
            ["dim_user (customer)",
             "user_key (integer, replaces user_id)",
             "user_id (natural key), gender_desc, age_range, age_band (Young 16-25, Adult 26-40, Middle 41-55, Senior 56+)",
             "Supports buyer counts and comparison of demand between gender and age segments without exposing raw ids."],
            ["dim_item (product)",
             "item_key (0 = Unknown item)",
             "item_id, item_name, brand_code, listed_price, price_band (Low/Medium/High/Premium/Unknown), category_key (FK to dim_category)",
             "Price-band revenue analysis, best-seller checks and brand assortment; the category key makes the snowflake link."],
        ],
        widths=[0.95, 1.05, 2.15, 2.15], font=7.8,
        caption="The three additional dimensions; dim_category (3-level catalogue) is also stored as a column-store dimension")
    b.p("dim_category carries category_key, cid1/cid2/cid3 ids and names. Items with no item_info record "
        "use category_key = 0 ('Unknown category') and item_key = 0 ('Unknown item'), so no orphan fact "
        "row is left unexplained.")

    # ---------------- 2.4 ----------------
    b.h2("2.4 Define Facts [2 marks]")
    b.table(
        ["Fact", "Definition", "Time additivity", "Product additivity", "Geography additivity", "Overall classification"],
        [
            ["quantity", "Units bought on the order line", "Additive", "Additive (sum across items is meaningful)", "Additive (sum across any group)", "Additive"],
            ["unit_price", "Listed price of the item in CNY at load time", "Non-additive (a sum of prices has no meaning)", "Non-additive", "Non-additive", "Non-additive"],
            ["gross_amount", "quantity x listed_price; NULL when the price is unknown", "Additive", "Additive", "Additive", "Additive"],
            ["year_month", "YYYYMM of the order date (partition key)", "Not a measure", "Not a measure", "Not a measure", "Not a measure (dimension key copy)"],
        ],
        widths=[0.85, 1.6, 1.05, 1.15, 1.1, 1.0], font=7.8,
        caption="Fact measures and additivity (the source has no geography attribute, so geography additivity is stated across user groups)")
    b.p("Facts align with the grain: each measure describes one item bought by one user in one basket. "
        "The unique row of the fact is (user_key, date_key, time_key, item_key, basket context) - in the "
        "source it is the row (user_id, item_id, datetime). gross_amount is an estimate because the source "
        "provides the listed price, not the transaction price actually paid; the report states this "
        "limit instead of hiding it.")

    # ---------------- 2.5 ----------------
    b.h2("Deliverable: DDL for Column-Store Tables [4 marks]")
    b.p("All five dimensions and the fact table are created with WITH (ORIENTATION = COLUMN) in openGauss "
        "7.0.0. dim_date uses the smart key date_key (YYYYMMDD), dim_time the hour 0-23, and the other "
        "dimensions use integer surrogate keys. The complete DDL is in sql/dimensions/01_dimensions_ddl.sql "
        "and sql/fact_tables/01_fact_ddl.sql. Examples:")
    b.code("""CREATE TABLE dim_date (
    date_key      INT NOT NULL PRIMARY KEY,
    full_date     DATE NOT NULL,
    day_of_week   SMALLINT, day_name VARCHAR(10), day_of_month SMALLINT,
    month_number  SMALLINT, month_name VARCHAR(12), quarter SMALLINT,
    year          SMALLINT, week_of_year SMALLINT, year_month INT,
    is_weekend    BOOLEAN, is_holiday BOOLEAN, holiday_name VARCHAR(60)
) WITH (ORIENTATION = COLUMN);

CREATE TABLE fact_order_line (
    date_key     INT NOT NULL,
    time_key     SMALLINT NOT NULL,
    user_key     INT NOT NULL,
    item_key     INT NOT NULL,
    quantity     INT NOT NULL,
    unit_price   NUMERIC(10,2),
    gross_amount NUMERIC(14,2),
    year_month   INT NOT NULL
) WITH (ORIENTATION = COLUMN);""")
    b.shot("S07_task2_column_store_ddl.png",
           "openGauss \\d+ output showing ORIENTATION=COLUMN for the fact table", width=6.2)


def task3(b):
    b.h1("Task 3: ETL Process Implementation [12 marks]")

    # ---------------- 3.1 ----------------
    b.h2("3.1 Define Data Sources and ETL Workflow [4 marks]")
    b.p("Data sources defined:")
    b.table(
        ["Source file", "Rows", "Fields used", "Target"],
        [
            ["user", "100,000", "user_id, gender, age_range", "stg_user -> oltp_user, dim_user"],
            ["user_order", "1,458,498", "user_id, item_id, count, datetime, dt", "stg_order -> oltp_basket, oltp_basket_line, fact_order_line"],
            ["item_info", "6,882,866 lines", "item_id, cid1-3 ids and names, brand_code, price, item_name, seg_name", "stg_item -> oltp_category, oltp_item, dim_category, dim_item"],
            ["user_click", "52,983,323", "user_id, item_id, datetime, dt", "not loaded (browsing process, possible extension)"],
            ["China State Council holiday schedule 2018/2019", "31 holiday dates", "holiday date and name", "dim_date (derived calendar)"],
        ],
        widths=[1.35, 0.9, 2.3, 1.75], font=8.0,
        caption="Data sources of the warehouse")
    b.p("Workflow: Extract -> Transform -> Load -> Verify. Extract: the Python scripts "
        "(scripts/cleaning/01_clean_jd.py) read the raw text files as comma-separated records. Transform: "
        "check the field count, clean quotes, fix truncated timestamps, remove duplicate order rows, keep "
        "missing prices as NULL, derive order_date, order_hour, year_month, age_band and price_band, and "
        "build the surrogate keys of the dimensions. Load: gsql COPY loads staging tables, then SQL "
        "INSERT ... SELECT loads the 3NF tables, dimensions and the column-store fact. Verify: "
        "sql/etl/03_verify.sql checks row counts, orphans and the date range. Rejected rows and fixed "
        "rows go to data/rejected/reject_log.csv and fix_log.csv.")
    b.fig_landscape(FIGS / "fig_etl_flow.png",
          "ETL workflow: the eight stages implemented in scripts/cleaning and sql/etl, from the "
          "source files to the verification step", width=6.5)

    # ---------------- 3.2 ----------------
    b.h2("3.2 Data Cleaning, Transformation Rules & Data Quality Checks [4 marks]")
    b.p("Data quality issue found in the raw data: a truncated timestamp. On 17 June 2018 many order rows "
        "have a datetime with no seconds part, for example \"2018-06-17 15:25:\" instead of "
        "\"2018-06-17 15:25:00\". The field has 16 characters instead of 19. Loading this string into a "
        "TIMESTAMP column would fail. In total 12,005 order timestamps have this form.")
    b.rich([("Part 1 - raw data. ", {"bold": True}),
            ("The raw user_order file shows the broken value (S08). The other real issues found in the same "
             "load are: 337 duplicate (user, item, datetime) rows, 98 item_info lines with broken quotes "
             "(rejected), 84,997 ordered items without a price (kept as NULL), and 692 ordered items with "
             "no item_info record (mapped to Unknown item, key 0).", {})])
    b.shot("S08_task3_raw_problem.png", "Raw JD user_order rows showing the truncated timestamp \"2018-06-17 15:25:\"", width=6.2)
    b.rich([("Part 2 - detection and handling code. ", {"bold": True}),
            ("The cleaning script detects a timestamp shorter than 19 characters whose last character is "
             "':', appends '00' seconds and writes the row to the fix log. Duplicate order rows and bad "
             "item lines are written to the reject log with their source line number.", {})])
    b.code("""# scripts/cleaning/01_clean_jd.py (excerpt)
if len(dt) == 16 and dt.endswith(':'):          # '2018-06-17 15:25:'
    dt_fixed = dt + '00'                         # -> '2018-06-17 15:25:00'
    stats['TRUNCATED_SECONDS_FIXED'] += 1
    log_fix('user_order', line_no, key, 'TRUNCATED_SECONDS_FIXED', 'FIXED_SECONDS_TO_00', dt)
...
seen = set()
if key in seen:                                  # duplicate (user, item, datetime)
    stats['DUPLICATE_ORDER_ROW'] += 1
    log_reject('user_order', line_no, key, 'DUPLICATE_ORDER_ROW', 'REJECTED', raw)
    continue
seen.add(key)""")
    b.shot("S09_task3_reject_log.png",
           "Reject log and fix log with issue codes and raw values (reject_log.csv, fix_log.csv)", width=6.2)
    b.rich([("Part 3 - cleaned data. ", {"bold": True}),
            ("The cleaned staging file has only valid timestamps (order_datetime = 2018-06-17 15:25:00), "
             "positive quantities and no duplicate order rows. The row count is 1,458,161 = 1,458,498 raw "
             "rows minus 337 duplicates.", {})])
    b.shot("S10_task3_cleaned_rows.png", "Cleaned staging rows (data/cleaned/stg_order.csv) after the fixes", width=6.2)
    b.rich([("Part 4 - error log table in the database. ", {"bold": True}),
            ("The ETL fix log table etl_fix_log stores the fixes and rejections inside openGauss "
             "(table, record key, issue code, action, raw value), so a manager can audit what the load "
             "changed. The files data/rejected/reject_log.csv (435 rows = 337 duplicates + 98 bad item "
             "lines) and fix_log.csv (first 5,000 of 12,005 fixed timestamps) are the same evidence.", {})])
    b.table(
        ["Issue code", "Rows", "Action", "Result in the warehouse"],
        [
            ["TRUNCATED_SECONDS_FIXED", "12,005", "Add ':00' seconds and log", "Valid TIMESTAMP loaded"],
            ["DUPLICATE_ORDER_ROW", "337", "Reject and log", "One copy kept; no double counting"],
            ["MALFORMED_QUOTE (item_info)", "98 lines", "Reject line and log", "Item dropped; ordered items use Unknown item key 0"],
            ["MISSING_PRICE", "84,997 known items", "Keep NULL (do not use 0)", "125,587 fact rows have gross_amount NULL; sums stay honest"],
            ["NO_ITEM_INFO (orphan candidates)", "692 items -> 2,856 order rows", "Map to dim_item key 0 'Unknown item'", "Orphan check = 0 with a documented reason"],
        ],
        widths=[1.35, 0.95, 1.65, 2.2], font=8.0,
        caption="Data quality rules and their effect (data/metadata/clean_summary.json)")

    # ---------------- 3.3 ----------------
    b.h2("3.3 Implement ETL Pipeline & Verification Queries [4 marks]")
    b.p("The pipeline is implemented as SQL scripts in sql/etl/ (00_load_staging.sql, "
        "00b_load_dim_date.sql, 01_load_oltp.sql, 02_load_dimensions_fact.sql) and the verification script "
        "sql/etl/03_verify.sql. It was run on openGauss 7.0.0; the output is in logs/etl_verify.out.")
    b.p("Verification query 1 - row count reconciliation (staging vs fact):")
    b.code("""SELECT 'staging_order_rows' AS check_name, COUNT(*) AS value FROM stg_order
UNION ALL
SELECT 'fact_order_line_rows', COUNT(*) FROM fact_order_line;
      check_name      |  value
----------------------+---------
 staging_order_rows   | 1458161
 fact_order_line_rows | 1458161
(2 rows)""")
    b.p("Verification query 2 - orphan record check (all four must be 0):")
    b.code("""SELECT 'orphan_dim_date' AS check_name, COUNT(*) AS value FROM fact_order_line f
LEFT JOIN dim_date d ON f.date_key = d.date_key WHERE d.date_key IS NULL
UNION ALL SELECT 'orphan_dim_time', COUNT(*) FROM fact_order_line f
LEFT JOIN dim_time t ON f.time_key = t.time_key WHERE t.time_key IS NULL
UNION ALL SELECT 'orphan_dim_user', COUNT(*) FROM fact_order_line f
LEFT JOIN dim_user u ON f.user_key = u.user_key WHERE u.user_key IS NULL
UNION ALL SELECT 'orphan_dim_item', COUNT(*) FROM fact_order_line f
LEFT JOIN dim_item i ON f.item_key = i.item_key WHERE i.item_key IS NULL;
   check_name    | value
-----------------+-------
 orphan_dim_date |     0
 orphan_dim_time |     0
 orphan_dim_user |     0
 orphan_dim_item |     0
(4 rows)""")
    b.p("Verification query 3 - date range check, dimension counts and the Unknown item count:")
    b.code(""" min_order_date      | max_order_date      | min_date_key | max_date_key
---------------------+---------------------+--------------+--------------
 2018-02-18 00:00:00 | 2019-02-18 00:00:00 |     20180218 |     20190218

   table_name    |  rows
-----------------+---------
 dim_date        |     366
 dim_time        |      24
 dim_user        |  100000
 dim_category    |    3299
 dim_item        |  537599
 fact_order_line | 1458161
(6 rows)

 rows_on_unknown_item = 2856      (692 ordered items with no item_info record -> key 0)""")
    b.p("Result: 125,587 order lines (8.6 % of the fact) carry gross_amount NULL because the listed "
        "price is unknown (84,997 known items plus the Unknown item); they are not set to zero. The total "
        "gross amount over the lines with a price is 329,628,822.65 CNY. The 2,856 rows on Unknown item "
        "are explained, so the orphan check is 0 for every dimension.")
    b.shot("S11_task3_etl_verify.png",
           "Verification outputs: row count reconciliation, orphan checks 0, date range 20180218-20190218",
           width=6.2)
