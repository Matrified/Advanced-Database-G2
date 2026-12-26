"""Build the report: report/G2_TT1L_Assignment1_FINAL.docx

Code comes from the tested scripts, diagrams from diagrams/, pictures from screenshots/ and
handwritten/. A picture that does not exist yet becomes a yellow box. Numbers that must be
read from a picture are in SEEN; until they are filled in, the report shows a yellow mark.

Usage: python scripts/report/01_build_report.py [file name.docx]
"""
import shutil
import sys
import time

import docx_parts
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt
from docx_parts import ROOT, Report, element, missing, numbers

OUT = ROOT / "report" / (sys.argv[1] if len(sys.argv) > 1 else "G2_TT1L_Assignment1_FINAL.docx")
SHOT = "screenshots/"
MEMBERS = [("Hadi Abdulla", "242UC243PP"), ("Toh Shi Jun", "252UC254RW"),
           ("Lee Xin Wei", "251UC2517T"), ("Teoh Xing Ru", "263UC243Z9")]

# Read from the pictures, never typed from memory.
SEEN = {
    # Total runtime in each picture, ms (picture 01 and the retakes 02 to 04)
    "q1_row": "343.837", "q1_col": "22.577", "q1_mot": "466.268",
    "q2_row": "109.077", "q2_col": "25.336", "q2_mot": "142.564",
    "q3_row": "399.374", "q3_col": "36.879", "q3_mot": "451.178",
    "q4_row": "0.041", "q4_col": "0.976", "q4_mot": "0.038",
    # Task 5, total runtime in each picture, ms
    "t5_plain": "1,207.8", "t5_index": "1,324.9", "t5_part": "1,177.6",
    "t5_rewritten": "198.3",
    "t5_both": "1,190.7",
    # Task 4, date and time of execution in the DBeaver status line
    "t41": "2026-12-27 00:17:50", "t43": "2026-12-27 05:28:27", "t44": "2026-12-27 05:29:02",
    "t45": "2026-12-27 05:31:39", "t46": "2026-12-27 05:32:19", "t47": "2026-12-27 05:34:11",
    # Task 6, answers in the pictures
    "a1_without": "Every 76 years", "a1_with": "2061",
    "a2_without": "China", "a2_with": "Bill Gates",
    "a3_without": "70 (Ichiro Suzuki)", "a3_with": "54 (Babe Ruth)",
}


def seen(key, picture):
    return SEEN.get(key, f"[[from {picture}]]")


def executed(r, key, picture, label):
    r.p("**Executed:** " + seen(key, picture) + " ({" + label + "})")


def cover(r):
    d = r.doc
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(40)
    p.add_run().add_picture(str(ROOT / "report/assets/mmu_logo.png"), width=Cm(7.5))
    p._p.xpath(".//wp:docPr")[0].set("descr", "Multimedia University logo")
    for text, size, bold, before in (
            ("Faculty of Computing & Informatics", 13, False, 10),
            ("CIT6234 Advanced Database", 15, True, 44), ("Trimester 2630", 12, False, 2),
            ("Assignment 1", 15, True, 34),
            ("A Sales Data Warehouse for JD.com Orders in openGauss", 21, True, 6),
            ("Group G2, Tutorial Section TT1L", 12, False, 40),
            ("Lecturer: Dr. Neoh Hoo Thye", 12, False, 2)):
        p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(before), Pt(2)
        run = p.add_run(text); run.font.size, run.bold = Pt(size), bold
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(24)
    t = r.grid([("**Name**", "**Student ID**")] + MEMBERS, [8, 5], size=11.5)
    docx_parts.shade(t.cell(0, 0), "E7E7E7"); docx_parts.shade(t.cell(0, 1), "E7E7E7")
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(34)
    p.add_run("Submission date: 27 December 2026")


def contents(r):
    p = r.doc.add_paragraph(); p.paragraph_format.page_break_before = True
    run = p.add_run("Contents"); run.bold, run.font.size = True, Pt(16)
    r.field(r.doc.add_paragraph(), 'TOC \\o "1-2" \\h \\z \\u', "Right-click and choose Update Field.")


def task1(r):
    r.h1("Task 1: Case Study and 3NF Model")
    r.h2("1.1 Case study")
    r.p("Our case study is JD.com, one of the largest online shops in China. The data was published by the authors "
        "of a user profiling paper at IJCAI 2019 [1] and can be downloaded from their GitHub page [2], shown in "
        "{dataset}. The authors took a random sample of 100,000 users and released their profiles, their orders "
        "from February 2018 to February 2019, and the details of the products. {files} lists the files we used.")
    r.table("files", "Source files used in Tasks 1 to 5", ["File", "Rows", "Key attributes"], [
        ["user_order", "1,458,498", "user_id, item_id, count, datetime"],
        ["item_info", "6,882,866", "item_id, three category levels, brand_code, price, item_name"],
        ["user", "100,000", "user_id, gender, age range"]], [3.2, 2.6, 10.2], right=(1,))
    r.picture(SHOT + "37_dataset_page.png", "dataset", "The dataset page of the authors on GitHub", height=12.5)
    r.p("The first order was placed on 18 February 2018 and the last on 18 February 2019. The order and item counts "
        "above leave out the header line, so they are one lower than on the GitHub page. A fourth file with 52,983,324 "
        "clicks is not used, because our questions are about sales.")
    r.p("The case is data-intensive because one year of orders from a sample of users already gives 1,458,161 clean "
        "order lines for 537,598 different products. An operational database is good at saving one order, but a "
        "question such as “how much did each category earn each month” has to read every one of those lines. The data "
        "suits OLAP because each line has a date, a time, a customer, a product and a category to group by, and a "
        "quantity and a price to add up. This gives a star schema with five dimensions, one more than the assignment "
        "asks for. Orders are also never changed after they are placed, so history can be loaded once and read "
        "many times.")
    r.p("The dataset has four limits that affect our results:", keep=True)
    r.bullets([
        "It has no order number. We treat everything a user bought at the same second as one order, which we call a basket.",
        "The price is the listed price of the product, not the amount paid. Revenue in this report therefore means "
        "quantity times listed price, before any discount.",
        "Of the 537,598 ordered products with details, 84,997 (15.8%) have no price. Another 692 ordered products "
        "have no usable record in item_info.",
        "It has no location column, so we cannot compare cities or provinces."])

    r.h2("1.2 Business processes")
    r.p("{processes} describes three processes behind the data. Each one supports a different decision.", keep=True)
    r.table("processes", "Three business processes of the shop", ["Process", "Description", "Data captured", "Management decision"], [
        ["Order placement", "A customer buys one or more products at the same time. Each product becomes one line "
         "with its own quantity.", "user_id, order date and time, item_id, quantity",
         "How much stock to buy, and which weeks need a promotion or more delivery staff"],
        ["Product catalogue management", "Staff list a product under three category levels and give it a brand and a "
         "price. The price can be left empty.", "item_id, item name, brand code, price, category ids and names",
         "Which categories to expand, which to drop, and where prices are missing"],
        ["Customer registration", "A person opens an account and fills in a profile. The profile stays the same "
         "while the person keeps ordering.", "user_id, gender code, age range",
         "Which age groups to aim a campaign at"]], [2.9, 5.2, 3.9, 4.0], size=9.5)

    r.h2("1.3 ERD, 3NF model and conceptual schema")
    r.p("{sketch} is our hand-drawn brainstorming sketch. {erd} is the final model, drawn in draw.io with the real column names of the "
        "tables in our database.")
    r.picture(SHOT + "handwritten brainstorming erd.jpeg", "sketch", "Our brainstorming sketch, with one CATEGORY box", width=14.5)
    r.picture("diagrams/01_3nf_erd.png", "erd", "ERD of the operational database in third normal form")
    r.p("**Many-to-many relationship.** One basket can hold many items, and one item appears in many baskets. "
        "`oltp_basket_line` resolves this. Its primary key is the basket key plus `item_id`, and it holds the "
        "quantity, which belongs to the pair and not to either side alone.")
    r.p("**Design change.** In the sketch, CATEGORY is one box with the names of all three levels. When we checked it "
        "against the rules of 3NF, it failed: `cid2_name` depends on `cid2`, and `cid1_name` depends on `cid1`, not on "
        "the key `cid3`. The name of a top category would be repeated in every small category below it. We split the "
        "box into three tables, so each name is stored once. {nf} checks the final model against each normal form.")
    r.table("nf", "How the model meets each normal form", ["Form", "Rule", "How our design meets it"], [
        ["1NF", "One value in each cell, and a key for each row",
         "Every item of a basket has its own row. We left out the source column seg_name, because it stores a list of "
         "words in one cell."],
        ["2NF", "No column depends on only part of the key",
         "The key of oltp_basket_line has three columns, and quantity needs all three. Item name and price need only "
         "item_id, so they are in oltp_item."],
        ["3NF", "No column depends on another non-key column",
         "Category names are not in oltp_item. Each level has its own table and points to the level above it."]],
        [1.4, 5.0, 9.6])
    r.p("{star} is the conceptual schema of the data warehouse. The fact table is in the middle. Four dimensions join "
        "to it directly, and `dim_category` joins through `dim_item`, so this branch has the shape of a snowflake.")
    r.picture("diagrams/02_star_schema.png", "star", "Star schema of the data warehouse")


def task2(r):
    r.h1("Task 2: Dimensional Model")
    r.h2("2.1 Business process")
    r.p("We chose **order placement**.")
    r.p("**Decisions it supports.** Managers use order data to decide which categories get more stock and advertising, "
        "when to run promotions, and which products to offer again to the same customers.")
    r.p("**Why this process.** The other two processes only describe products and customers. They have no quantity or "
        "amount, and the dataset does not record when a product or a profile changed. Orders have both a time and "
        "numbers, and they connect to the customer and the product.")
    r.p("**Measurements needed.** Stakeholders need revenue at listed price, units sold, number of order lines, number of "
        "buyers, growth from month to month, and the share of buyers who return.")

    r.h2("2.2 Grain")
    r.p("**One row in the fact table represents: one item line in one user’s order at one time.**")
    r.p("**What is lost at a higher level.** With one row for each basket we would keep the total, but not know which "
        "products and categories were in it, or how many units of each were bought. The category reports in Task 4 "
        "would be impossible.")
    r.p("**A query that would be wrong at order level:** the revenue of each category in November 2018.", keep=True)
    r.code("SELECT c.cid1_name_en AS category, ROUND(SUM(f.gross_amount), 0) AS revenue_yuan\nFROM fact_order_line f\n"
           "JOIN dim_item     i ON i.item_key     = f.item_key\nJOIN dim_category c ON c.category_key = i.category_key\n"
           "WHERE f.year_month = 201811\nGROUP BY c.cid1_name_en;")
    r.p("Of the 790,148 baskets, 96,992 contain items from more than one top category, but a row for a whole basket can carry only "
        "one. We tested this by giving each basket to the category with its largest amount. Cleaning & Paper then shows 1,186,958 "
        "yuan instead of 1,217,782, which is 2.5% too low, because cheap items bought together with something expensive are counted "
        "in the other category. Home Appliances shows 12,070,943 yuan instead of 11,974,338, which is too high.")
    r.p("{grain} compares the number of rows at each grain, and {worksheet} is our worksheet.", keep=True)
    r.table("grain", "Row count at our grain and at two other grains", ["Grain", "Rows"], [
        ["Order line (our choice)", "1,458,161"], ["Basket (one user at one time)", "790,148"],
        ["Day", "366"]], [8, 4], right=(1,))
    r.picture(SHOT + "handwritten grain sheet.jpeg", "worksheet", "Our handwritten grain worksheet")

    r.h2("2.3 Dimensions")
    r.h3("Date dimension")
    r.p("`dim_date` has 366 rows, one for each day from 18 February 2018 to 18 February 2019. The customers are in China, "
        "so the holidays follow the official notices of the State Council for 2018 [3] and 2019 [4]. {holidays} shows "
        "the result of the query below: 33 holiday dates.")
    r.code("SELECT * FROM dim_date WHERE is_holiday = TRUE ORDER BY full_date;")
    r.picture(SHOT + "12_date_holidays.png", "holidays", "All 33 public holidays in the period of the data")
    r.p("Spring Festival 2018 began on 15 February, three days before our data starts, so only four of its seven days are "
        "in the table. The New Year holiday of 2019 began on 30 December 2018, so two of its days are in the "
        "fourth quarter of 2018.")
    r.p("{dateattr} lists the attributes we use most. {quarters} counts the holidays in each quarter.", keep=True)
    r.table("dateattr", "Attributes of dim_date and how a manager uses them", ["Attribute", "Use for a manager"], [
        ["day_name, is_weekend", "Compares weekdays with weekends when planning delivery staff"],
        ["month_name, quarter, year", "Groups sales into the periods used in reports, such as the last quarter of 2018 in Task 4.4"],
        ["year_month", "Follows growth from month to month, as in Task 4.7"],
        ["is_holiday, holiday_name", "Shows which festivals raise or lower orders, so stock can be planned before each one"]], [5.0, 11.0], size=9.5)
    r.sql("sql/dimensions/02_date_checks.sql", "SELECT 'Q'", "-- 3.")
    r.picture(SHOT + "13_date_quarters.png", "quarters", "Number of holidays in each quarter", width=13)
    r.p("**Distribution:** Q1: 12 holidays, Q2: 9 holidays, Q3: 3 holidays, Q4: 9 holidays. Q1 holds days of both "
        "years: four in 2018 and eight in 2019.")
    r.p("**Do orders rise or fall on holidays?** We compared the average number of order lines on a holiday, on a "
        "weekend that is not a holiday, and on a weekday that is not a holiday ({volume}).", keep=True)
    r.sql("sql/dimensions/02_date_checks.sql", "SELECT CASE WHEN")
    r.picture(SHOT + "14_date_volume.png", "volume", "Order lines per day by type of day", width=14)
    r.p("They fall. A holiday has 3,473.1 order lines on average and a weekday has 4,003.2, which is 13.2% fewer. The real "
        "drop is larger, because the Dragon Boat holiday of 16 to 18 June 2018 fell on JD’s yearly 18 June sale. Without those "
        "three days, holidays average 2,825.7 lines, 29.4% below a weekday. {festivals} shows how different the "
        "holidays are. For a manager this means that Spring Festival is a time to plan fewer orders, while a sale "
        "matters more than the calendar: the busiest day of all was 11 November 2018, with 39,110 order lines. It is not a public holiday, but it is the day of the Singles’ Day sale.")
    r.table("festivals", "Order lines per day in each holiday", ["Holiday", "Days in data", "Order lines", "Lines per day"], [
        ["Spring Festival 2018", "4", "5,769", "1,442.3"], ["Qingming Festival", "3", "7,578", "2,526.0"],
        ["Labour Day", "3", "8,604", "2,868.0"], ["Dragon Boat Festival", "3", "29,841", "9,947.0"],
        ["Mid-Autumn Festival", "3", "10,675", "3,558.3"], ["National Day", "7", "24,331", "3,475.9"],
        ["New Year 2019 (30 Dec to 1 Jan)", "3", "13,506", "4,502.0"], ["Spring Festival 2019", "7", "14,309", "2,044.1"]],
        [6.4, 2.8, 2.8, 2.8], right=(1, 2, 3))
    r.h3("Other dimensions")
    r.p("Each dimension has its own integer key. `user_key`, `item_key` and `category_key` are numbers we generate "
        "while loading. `date_key` is the date written as a number, such as 20181111, and `time_key` is the hour. "
        "The fact table stores only these keys. If JD changes its own product ids, our history does not break. {dims} explains the attributes.")
    r.table("dims", "Attributes of the other four dimensions and how a manager uses them", ["Dimension and key", "Attribute", "Use for a manager"], [
        ["dim_user\n(user_key)", "user_id", "Finds one customer again in the source system"],
        ["", "gender_code", "Compares two customer groups. The source gives only 0 and 1 and does not say which is which."],
        ["", "age_range", "Shows the exact age range from the profile"],
        ["", "age_band", "Puts the ranges into four groups that are large enough for a campaign"],
        ["dim_item\n(item_key)", "item_id, item_name", "Names the product to reorder or promote"],
        ["", "brand_code", "Compares brands before a supplier meeting"],
        ["", "listed_price", "Shows the price behind the revenue"],
        ["", "price_band", "Shows if a category earns from cheap or expensive products"],
        ["dim_category\n(category_key)", "cid1_name_en", "Top level for company reports. The English names are our own translation."],
        ["", "cid2_name", "Middle level, for a department manager"],
        ["", "cid3_name", "Lowest level, for the buyer of one product type"],
        ["dim_time\n(time_key)", "hour_label", "Shows the busiest hours for planning staff and servers"],
        ["", "period_of_day", "Compares night, morning, afternoon and evening"],
        ["", "is_evening_peak", "Separates 19:00 to 23:59, when a flash sale could run"]], [3.6, 3.7, 8.7], size=9.5)

    r.h2("2.4 Facts")
    r.p("{facts} shows across which dimensions each fact can be added.", keep=True)
    r.table("facts", "Facts and how they can be added", ["Fact", "Across time", "Across product", "Across geography", "Type"], [
        ["quantity", "Can be added", "Can be added", "No location in the data", "Fully additive"],
        ["gross_amount", "Can be added", "Can be added", "No location in the data", "Fully additive"],
        ["unit_price", "Cannot be added", "Cannot be added", "No location in the data", "Non-additive"]],
        [2.8, 2.9, 2.9, 4.0, 3.2])
    r.p("Quantity and gross amount can also be added across customers. If the shop had a location, both could be added "
        "across it too. We have no semi-additive fact, because that would need a balance such as stock at the end of a day.")
    r.bullets([
        "**quantity** fits the grain because the source records it for one item in one order.",
        "**gross_amount** is quantity times unit price of that same line, so it belongs to one row.",
        "**unit_price** is the listed price of the item on that line. Adding the prices of two items means nothing. We use "
        "it for averages and maximums."])
    r.p("**What identifies a row.** `order_line_no`, the line number in the source file, is the primary key. The four "
        "dimension keys are not enough, because `time_key` holds only the hour: 15,666 rows share their four keys with "
        "at least one other row. `year_month` is not a fact. It repeats the month of `date_key`, so Task 5 can partition by it.")

    r.h2("Deliverable: DDL for the column-store tables")
    r.p("All six tables use `WITH (ORIENTATION = COLUMN)`. Column-store tables in openGauss do not support foreign keys, "
        "so the links are written as comments and checked by the orphan query in Task 3.3. {ddl} shows the finished fact table in the database.")
    r.sql("sql/dimensions/01_dimensions_ddl.sql")
    r.sql("sql/fact_tables/01_fact_ddl.sql")
    r.picture(SHOT + "23_ddl_fact.png", "ddl", "The fact table in the database. The last line shows orientation=column.")


def task3(r):
    r.h1("Task 3: ETL Process")
    r.h2("3.1 Data sources and workflow")
    r.p("The sources are the three text files in {files}. {etl} shows how they move through the three stages.")
    r.picture("diagrams/03_etl_flow.png", "etl", "ETL workflow with the row count at each step", height=17.5)
    r.bullets([
        "**Extract.** The order file is copied into `stg_order_raw` exactly as it is. Every column there is text, so a broken "
        "value is loaded and can be examined. The user file goes to `stg_user`. The item file is 1.9 GB, so a "
        "Python script reads it line by line and keeps only products that were ordered.",
        "**Transform.** SQL repairs what can be repaired, rejects what cannot, and writes both to log tables. The clean "
        "orders go to `stg_order` with proper data types.",
        "**Load.** The clean rows fill the 3NF tables, then the dimensions, then the fact table. The last script checks the result."])

    r.h2("3.2 Data cleaning and quality checks")
    r.p("{rules} lists every problem we found in the files and how we handled it.", keep=True)
    r.table("rules", "Problems found, what we did, and how many rows", ["File", "Problem", "Action", "Rows"], [
        ["user_order", "Same user, item and time twice", "Rejected, first row kept", "338"],
        ["user_order", "Seconds missing in the time", "Seconds set to 00", "11,980"],
        ["user_order", "Product not in item_info", "Linked to the Unknown item", "692 items"],
        ["user_order", "No user, unknown user, bad quantity or wrong date format (simulated)", "Rejected", "1 each"],
        ["item_info", "Wrong number of fields", "Rejected", "76"],
        ["item_info", "Quotation mark not closed", "Rejected", "22"],
        ["item_info", "No price", "Kept, price left empty", "84,997"]], [2.4, 6.6, 4.8, 2.2], right=(3,))
    r.p("The real file has missing seconds and duplicates, but no missing users, negative quantities or mixed date formats. To "
        "test those rules we added five bad rows and marked them with `is_simulated = TRUE`. One of the 338 "
        "duplicates is simulated. The file has 12,005 times without seconds. Of these, 25 were duplicates and were rejected, "
        "so 11,980 were repaired.")
    r.p("**1. Raw data.** {raw} shows line 2, which is correct, two real lines without seconds (55 and 56), and our five "
        "simulated rows.", keep=True)
    r.picture(SHOT + "24_dq_raw.png", "raw", "Raw rows before cleaning: no user, a user that does not exist, quantity −2, "
              "another date format, and a copy of line 2")
    r.p("**2. Handling the problems.** Step 1 repairs the time and gives each bad row an issue code. Step 2 numbers the "
        "copies of the same order line, so every copy after the first can be rejected.")
    r.sql("sql/etl/02_clean_orders.sql", "-- Step 1.", "-- Step 5.", size=8)
    r.p("**3. Cleaned data.** {clean} runs on the same eight line numbers. Only three rows are left, and the two "
        "repaired times now end in :00.", keep=True)
    r.picture(SHOT + "25_dq_clean.png", "clean", "The same line numbers after cleaning")
    r.p("**4. Error log.** Rejected rows go to `etl_reject_log` and repaired rows to `etl_fix_log`. Both keep the file, "
        "the line number, an issue code, the action, the original value and the time. Anyone can go back to the "
        "source line and check our decision. {log} shows the entries for our seven problem rows.", keep=True)
    r.picture(SHOT + "26_dq_log updated.png", "log", "Log entries for the seven problem rows")
    r.p("We keep products without a price, because the order itself is real and still counts in units. Filling in an average "
        "price would invent revenue. As a result, 125,587 of the 1,458,161 fact rows have no amount, and `SUM` skips them.")

    r.h2("3.3 Loading and verification")
    r.p("The fact load replaces each source id with its dimension key. An item that has no record gets key 0, the "
        "Unknown item, so its 2,856 order lines are not lost.")
    r.sql("sql/etl/05_load_fact.sql", end="ANALYZE")
    r.p("The comment in the code describes a mistake we made. Our first version joined on `CAST(order_datetime AS DATE)`. "
        "Our database runs in Oracle compatibility mode, where this keeps the time of day, so only orders placed exactly "
        "at midnight matched. Only 93 rows were loaded. The row count check showed the problem, and joining on the date number fixed it.")
    r.p("These checks run after every load. {verify} shows the results.", keep=True)
    r.sql("sql/etl/06_verify.sql", "-- 1.", size=8)
    r.picture(SHOT + "27_verify.png", "verify", "Results of the three verification queries", height=11)
    r.bullets([
        "**Row count.** 1,458,503 raw rows minus 342 rejected rows gives 1,458,161, the same as the fact table.",
        "**Orphans.** 0 for every dimension that the fact table points to.",
        "**Date range.** 20180218 to 20190218, the period of the source file."])


def task4(r):
    r.h1("Task 4: SQL Implementation")
    r.p("All amounts are in yuan at listed price. The date and time of each run are given below its output.")

    r.h2("4.1 Stored procedure: monthly category report")
    r.p("The category manager needs the same report every month. The procedure takes the month and the lowest revenue worth "
        "showing, and saves a ranked report in a table that can be opened directly.")
    r.sql("sql/procedures/01_sp_monthly_category_report.sql", "CREATE TABLE")
    r.sql("sql/procedures/02_call_procedure.sql")
    r.picture(SHOT + "28_t41_procedure.png", "sp", "First five rows of the report for November 2018")
    r.p("**What it tells a manager:** Home Appliances earned the most in November 2018, 11,974,338 yuan from 6,578 buyers, "
        "1.8 times as much as Computers & Office in second place.")
    executed(r, "t41", "28_t41_procedure.png", "sp")

    r.h2("4.2 Trigger: unusually large orders")
    r.p("A very large quantity can be a typing mistake or a reseller. The rule is that more than 100 units of one item "
        "is saved but reported, and more than 500 units is refused until a manager approves it.")
    r.sql("sql/triggers/01_trg_check_large_order.sql", "CREATE TABLE")
    r.p("We tested it with an order of 150 units and an order of 600 units. The test runs inside a transaction that is rolled "
        "back, so the real data does not change.", keep=True)
    r.sql("sql/triggers/02_test_trigger.sql", "BEGIN;")
    r.picture(SHOT + "29_t42_before.png", "trg1", "Before: the audit table is empty")
    r.picture(SHOT + "30_t42_after.png", "trg2", "After: the order of 150 units is flagged for review")
    r.picture(SHOT + "31_t42_blocked.png", "trg3", "The order of 600 units is refused")
    r.p("**What it tells a manager:** the 150-unit order went through and is on the list to be checked, while the 600-unit "
        "order was stopped before it was saved.")
    r.p("**Executed:** 2026-12-27 00:27:34 ({trg1}) and 2026-12-27 00:29:14 ({trg2}). The refused order is in {trg3}.")

    r.h2("4.3 User-defined function: repeat buyers")
    r.p("The function measures loyalty to a product. It counts how many of its buyers bought it again on another day, and "
        "returns High (15% or more), Medium (8% or more) or Low. With fewer than 30 buyers the percentage would jump "
        "around too much, so the function says so instead. We chose the limits of 15% and 8% ourselves.")
    r.sql("sql/functions/01_fn_repeat_buyer_level.sql", "CREATE OR REPLACE")
    r.sql("sql/functions/02_use_function.sql", "SELECT")
    r.picture(SHOT + "32_t43_function.png", "fn", "Repeat-buyer level of the five best-selling cleaning and paper items")
    r.p("**What it tells a manager:** about one in five buyers of the two best-selling tissue products came back for more, "
        "so a repeat-delivery offer fits these products better than the last detergent on the list, with 6.6%.")
    executed(r, "t43", "32_t43_function.png", "fn")

    r.h2("4.4 Complex query: where to invest")
    r.p("The question is: based on the last quarter of 2018, which categories should we invest in, watch or review? A "
        "category is marked Invest if it earned at least 5 million yuan and the average listed price of its order lines is at least 150 "
        "yuan. It is marked Monitor from 1.5 million yuan. Anything below that is marked Urgent Review.")
    r.sql("sql/analytical_queries/01_complex_query.sql", "SELECT")
    r.picture(SHOT + "33_t44_complex.png", "complex", "The action for each of the 38 categories")
    r.p("**What the manager should do:** put next quarter’s extra stock and advertising into Home Appliances, Computers & "
        "Office and Mobile Phones, the only three categories marked Invest.")
    executed(r, "t44", "33_t44_complex.png", "complex")

    r.h2("4.5 Grouping with subtotals")
    r.p("`ROLLUP` adds a subtotal for each category and a grand total. `COALESCE` replaces the empty labels of those rows, "
        "and `HAVING` hides groups below 5,000 units. Items without a price are left out, because they have no price band.")
    r.sql("sql/analytical_queries/02_rollup.sql", "SELECT")
    r.picture(SHOT + "34_t45_rollup.png", "rollup", "Largest totals and subtotals of 2018")
    r.p("**What it tells a manager:** Home Appliances depends on premium products, which bring in 48.6 of its 63.7 "
        "million yuan from 27% of its order lines.")
    executed(r, "t45", "34_t45_rollup.png", "rollup")

    r.h2("4.6 View: monthly category revenue")
    r.p("The view hides the joins, so a manager or a reporting tool can read one simple table.")
    r.sql("sql/analytical_queries/03_view.sql", "CREATE")
    r.sql("sql/analytical_queries/04_use_view.sql")
    r.picture(SHOT + "35_t46_view.png", "view", "The view for November 2018")
    r.p("**What it tells a manager:** Food & Drinks has the most buyers of the top five, 8,969, but earns only 3.1 million yuan, so "
        "it brings people in while Home Appliances brings the money.")
    executed(r, "t46", "35_t46_view.png", "view")

    r.h2("4.7 Window function: monthly growth")
    r.p("**Why a window function:** `LAG` puts last month’s revenue on the same row as this month’s, so growth can be "
        "calculated without joining the table to itself. February 2018 and February 2019 are left out because the data covers only "
        "part of them, and their growth would be misleading.")
    r.sql("sql/analytical_queries/05_window_growth.sql", "WITH")
    r.picture(SHOT + "36_t47_window.png", "window", "Monthly growth of Mobile Phones")
    r.p("**What it tells a manager:** phone sales grew 67.3% in November 2018 and fell 25.1% in December, so stock for "
        "phones should be ready before November.")
    executed(r, "t47", "36_t47_window.png", "window")

    storage(r)


def storage(r):
    r.h2("4.8 Row-store, column-store and MOT")
    r.p("We loaded the same 1,458,161 rows into three tables with the same columns and the same primary key. Only the "
        "storage engine differs. The amounts are `DOUBLE PRECISION` in all three, because `SUM` on a `NUMERIC` "
        "column failed in MOT on our version of openGauss. {engines} shows two of the finished tables.")
    r.sql("sql/storage_benchmarks/01_create_tables.sql", "CREATE TABLE fact_order_line_row", "INSERT INTO", size=8)
    r.picture(SHOT + "05_t48_tables.png", "engines", "The column-store and MOT tables. MOT is a foreign table on mot_server.", height=16)
    r.p("We ran three analytical queries, as the task asks, and added a fourth that reads one row, because short lookups are what "
        "MOT is made for. The first run of each query is not counted, because it also loads data into memory. {q1} to {q4} show the plans, and {t48seen} puts the times side by side.")

    r.h3("Query 1: aggregation (monthly revenue report)")
    r.code("EXPLAIN (ANALYZE, COSTS OFF)\nSELECT year_month, COUNT(*) AS order_lines, SUM(gross_amount) AS revenue\n"
           "FROM fact_order_line_row GROUP BY year_month;     -- then _col and _mot")
    r.picture(SHOT + "01_t48_q1.png", "q1", "Query 1 on row-store, column-store and MOT")
    r.bullets([
        "**Column-store wins** because it reads only the two columns in the query and adds them up in batches (Vector Hash Aggregate).",
        "**Row-store loses** because it has to read all nine columns of every row to get two of them.",
        "**MOT loses** although its data is in memory, because it hands the 1,458,161 rows to the query one at a time."])
    r.h3("Query 2: few columns with a filter (high-value order lines)")
    r.code("EXPLAIN (ANALYZE, COSTS OFF)\nSELECT user_key, item_key, gross_amount FROM fact_order_line_row\n"
           "WHERE year_month = 201811 AND gross_amount >= 5000;     -- then _col and _mot")
    r.picture(SHOT + "02_t48_q2.png", "q2", "Query 2 on row-store, column-store and MOT")
    r.bullets([
        "**Column-store wins** again, but by less than in Query 1, because it must read four columns and put the 1,305 matching rows together.",
        "**Row-store** has no index on these columns, so it reads the whole table and throws 1,456,856 rows away.",
        "**MOT is slowest** because the memory engine returns every row and the filter is applied afterwards. The plan shows this: "
        "“Memory Engine returned rows: 1458161”."])
    r.h3("Query 3: full scan with many aggregates (annual summary)")
    r.code("EXPLAIN (ANALYZE, COSTS OFF)\nSELECT COUNT(*), SUM(quantity), AVG(quantity), MAX(unit_price),\n"
           "       SUM(gross_amount), AVG(gross_amount) FROM fact_order_line_row;     -- then _col and _mot")
    r.picture(SHOT + "03_t48_q3.png", "q3", "Query 3 on row-store, column-store and MOT")
    r.bullets([
        "**Column-store wins** because the six results need only three columns, and each is calculated on batches of values.",
        "**Row-store loses** because the six calculations are done row by row, 1,458,161 times.",
        "**MOT loses** for the same reason, and passing each row out of the memory engine adds a little more time."])
    r.h3("Query 4: one row by its key (open one order line)")
    r.code("EXPLAIN (ANALYZE, COSTS OFF)\nSELECT * FROM fact_order_line_row WHERE order_line_no = 700000;     -- then _col and _mot")
    r.picture(SHOT + "04_t48_q4.png", "q4", "Query 4 on row-store, column-store and MOT")
    r.bullets([
        "**MOT and row-store** are both far below a millisecond. The index leads straight to one complete row.",
        "**Column-store loses** because it has to collect the nine values of the row from nine separate places."])

    r.h3("Results")
    rows = []
    for q, name, pic in (("q1", "1. Aggregation", "01_t48_q1.png"), ("q2", "2. Filter", "02_t48_q2.png"),
                         ("q3", "3. Full scan", "03_t48_q3.png"), ("q4", "4. One row", "04_t48_q4.png")):
        rows.append([name, *(seen(f"{q}_{e}", pic) for e in ("row", "col", "mot"))])
    r.table("t48seen", "Execution times in the pictures above, in ms", ["Query", "Row-store", "Column-store", "MOT"], rows,
            [4, 4, 4, 4], right=(1, 2, 3))
    r.p("One run can be lucky or unlucky, so we also ran each query five more times in one session. {t48median} has the median.")
    r.table("t48median", "Median of five runs, in ms", ["Query", "Row-store", "Column-store", "MOT", "Fastest"], [
        ["1. Aggregation", "364.949", "25.243", "426.937", "Column, 14.5 times row"],
        ["2. Filter", "118.865", "27.012", "165.065", "Column, 4.4 times row"],
        ["3. Full scan", "488.645", "47.637", "537.534", "Column, 10.3 times row"],
        ["4. One row", "0.036", "0.901", "0.032", "MOT and row, about equal"]], [3.2, 2.6, 3.0, 2.6, 4.6], right=(1, 2, 3))
    r.p("**Many sessions writing at once.** MOT is designed for this case, so we tested it too. Eight sessions "
        "each sold one unit 2,000 times, spread over the same 100 products. We ran the test three times for row-store and MOT. {writes} has the results.")
    r.table("writes", "Eight sessions updating the same 100 rows", ["Engine", "Updates saved per second", "Updates refused"], [
        ["Row-store", "3,282 to 3,608", "0 of 16,000"], ["MOT", "3,392 to 3,709", "828 to 842 of 16,000 (about 5%)"],
        ["Column-store (200 updates per session, one test)", "1,387", "55 of 1,600"]], [7, 4.4, 4.6])
    r.p("MOT was not clearly faster on our laptop. It does not lock a row. It checks for a conflict when the transaction "
        "ends (optimistic concurrency control) and refuses the update if another session changed the row first. The program must "
        "then try again. Row-store makes the second session wait, so no update was refused.")
    r.h3("Recommendation to the manager")
    r.p("**Use column-store for reporting queries that read many rows but few columns, use MOT for short single-row queries that very "
        "many users send at the same time, but use row-store for everyday order entry and update queries.**")
    r.p("For single rows and updates MOT was about as fast as row-store in our tests, not clearly faster, and it needs the whole table in memory. We would keep orders in row-store "
        "and move a table to MOT only after a test on the real server shows a gain.")


def task5(r):
    r.h1("Task 5: Performance Optimisation")
    r.p("The query is the one from Task 4.4, word for word. To compare fairly, we made four copies of the fact table with the same "
        "rows and the same name, each in its own schema. Changing `search_path` chooses the copy, so the query text never changes. {versions} lists the copies, and {t5tables} shows two of them in the database.")
    r.table("versions", "Four versions of the fact table", ["Schema", "Indexes", "Partitions"], [
        ["t5_plain", "None", "None"], ["t5_index", "year_month, date_key, item_key", "None"],
        ["t5_part", "None", "13, one for each month"], ["t5_both", "The same three, inside each partition", "13, one for each month"]],
        [3, 7, 5])
    r.h2("5.1 Indexing strategy")
    r.p("We indexed the column in the filter (`year_month`) and the two columns used in joins (`date_key`, `item_key`). For "
        "column-store tables openGauss creates psort indexes.")
    r.sql("sql/optimisation/01_create_versions.sql", "CREATE INDEX idx_fact_month ON t5_index", "CREATE INDEX idx_fact_month ON t5_both")
    r.h2("5.2 Partitioning strategy")
    r.p("The query asks for one quarter, so we split the table by month. The database can then skip the other ten months.")
    r.sql("sql/optimisation/01_create_versions.sql", "CREATE TABLE t5_part", "PARTITION p201805")
    r.code("    -- ... one partition for each month up to p201902\n);\nANALYZE t5_part.fact_order_line;")
    r.p("`ANALYZE` matters. Without it the database does not know how many rows each partition holds and can choose a slow plan.")
    r.picture(SHOT + "11_t5_tables.png", "t5tables", "The indexed version, and the version with indexes and 13 partitions")
    r.h2("5.3 Before and after")
    r.p("The next pages show the plan of the same query on each version of the table. The first, uncounted run "
        "loaded the data into memory.")
    r.code("SET search_path = t5_plain, public;     -- then t5_index, t5_part and t5_both\nEXPLAIN (ANALYZE, COSTS OFF)\n"
           "SELECT ...                              -- the query of Task 4.4")
    r.turn(True)
    for file, label, text in (("06_t5_before.png", "t5a", "Before: no indexes and no partitions"),
                              ("07_t5_indexes.png", "t5b", "After: indexes only"),
                              ("08_t5_partitions.png", "t5c", "After: partitions only. The plan reads partitions 9 to 11."),
                              ("09_t5_both.png", "t5d", "After: indexes and partitions"),
                              ("10_t5_rewritten.png", "t5e", "Extra step: the rewritten query on the partitioned table")):
        r.picture(SHOT + file, label, text, width=26, height=15.2)
    r.turn(False)
    r.p("{t5times} has two columns of times: the run in {t5a} to {t5d}, and the median of five runs in one earlier session. In the "
        "single runs the indexes made the query 9.7% slower, the partitions 2.5% faster and both together 1.4% faster. The median "
        "is the fairer number, and it is also far below 40%.", keep=True)
    r.table("t5times", "Execution time before and after, in ms", ["Optimisation", "Time in the plan above", "Median of 5 runs", "Change in median"], [
        ["Before (no indexes, no partitions)", seen("t5_plain", "06_t5_before.png"), "1,387.05", "–"],
        ["After (indexes only)", seen("t5_index", "07_t5_indexes.png"), "1,269.52", "8.5% faster"],
        ["After (partitions only)", seen("t5_part", "08_t5_partitions.png"), "1,229.02", "11.4% faster"],
        ["After (both)", seen("t5_both", "09_t5_both.png"), "1,296.04", "6.6% faster"]], [6, 3.7, 3.2, 3.2], right=(1, 2, 3))
    r.h2("5.4 Why the gain is below 40%")
    r.bullets([
        "**The indexes are not used.** No plan contains an index scan. The query needs 463,673 of the 1,458,161 rows, about one "
        "in three. Reading the needed columns from start to end is cheaper than looking up that many rows through an index. In {t5b} the query "
        "is slower than before and in the median it is faster, so the difference is normal variation between runs.",
        "**The partitions work, but on a small part of the query.** The plan reads only partitions 9 to 11 (October to December), and the scan "
        "of the fact table drops from about 32 ms ({t5a}) to about 10 ms ({t5c}). That saves little when the whole query takes more than 1,100 ms.",
        "**Most of the time goes to one sort.** `COUNT(DISTINCT user_key)` makes openGauss sort 437,241 joined rows by category. "
        "The sort does not fit in its memory and writes 26 MB to disk. In {t5a} the joins finish at about 121 ms and the sort at "
        "about 1,067 ms, out of 1,208 ms in total. Neither an index nor a partition removes this step."])
    r.p("**What we would do differently.** We looked for the slow step first and then changed the query. The new version makes one row for "
        "each buyer in each category, so counting buyers becomes a simple `COUNT(*)` and the sort disappears. It gives the same 38 rows. {t5extra} compares it with the original query.")
    r.sql("sql/optimisation/02_rewritten_query.sql", "SELECT category", size=8)
    r.table("t5extra", "Extra tests, median of 5 runs, in ms", ["Test", "Table version", "Time", "Compared with 1,387.05 ms"], [
        ["Original query, 256 MB sort memory", "Plain", "518.81", "62.6% faster"],
        ["Rewritten query", "Plain", "228.32", "83.5% faster"], ["Rewritten query", "Partitions", "203.09", "85.4% faster"],
        ["Rewritten query", "Both", "189.70", "86.3% faster"]], [6, 3.2, 2.6, 4.3], right=(2, 3))
    r.p("{t5e} shows the rewritten query on the partitioned table. It ran in " + seen("t5_rewritten", "10_t5_rewritten.png") +
        " ms. For this data the wording of the query matters more than indexes and partitions. Partitions become more useful as "
        "the table grows, because a query on one quarter still reads only three months.")


def task6(r):
    r.h1("Task 6: Vector Database and RAG")
    r.h2("6.1 Scenario and justification")
    r.p("We chose **Natural Questions (UDA NQ)** [5], [6] from the recommended table. It has 2,477 real Google questions, each with the "
        "Wikipedia article that contains the answer. The questions point to 645 articles. The scenario is a help desk that answers a question in normal "
        "language from a set of long documents.")
    r.p("**Queries and data.** People type short questions in lower case, often without the exact name of the thing they want. The "
        "articles are long and use formal language. For example, one question is “who has the most money in the world in 2018”. "
        "The right article is titled “The World’s Billionaires”. {concepts} compares the two ways to search.")
    r.table("concepts", "Keyword search and vector search", ["", "Keyword search (SQL LIKE, BM25)", "Vector search"], [
        ["What it compares", "The words themselves", "The meaning, as a list of numbers"],
        ["Different words, same meaning", "Missed: “most money” does not match “billionaires”", "Found, because the two texts have similar numbers"],
        ["Exact names and codes", "Strong, because a rare name is a clear signal", "Weaker, because similar names have similar numbers"],
        ["Common words", "Can lead to a wrong text that repeats them", "Less affected"]], [3.8, 6.1, 6.1], size=9.5)
    r.p("In our own test, keyword search did not find the billionaires article in its first ten results. Its first result was "
        "Mohamed Salah, a footballer. Vector search returned the right article first. We chose this dataset over the others because its answers "
        "are known, so we can measure quality, and because 645 articles fit on a laptop.")

    r.h2("6.2 Vector database and embeddings")
    r.p("DataVec, the vector engine, is built into openGauss 7.0.0-RC3, so the `vector` type works without an extension [7]. "
        "The embedding model is all-minilm [8]. It runs on our own computer in Ollama and turns a text into 384 numbers.")
    r.sql("sql/vector_rag/01_rag_ddl.sql", "CREATE TABLE")
    r.sql("sql/vector_rag/02_rag_indexes.sql", "-- vector_cosine")
    r.p("**Why L2 distance.** The example in the assignment uses cosine distance, but building that index crashed our openGauss "
        "version. We measured the length of all 17,628 embeddings, and every one is 1.0000. For vectors of length 1, the squared L2 distance "
        "equals 2 − 2 × cosine similarity, so both put the results in the same order. Nothing is lost by using L2.")
    r.p("**The pipeline** has three steps: cut each article into passages of about 1,000 characters, send them to the model, and copy "
        "the text and the numbers into openGauss. The model reads at most 256 tokens, so a whole article would be cut off. "
        "Neighbouring passages share 150 characters, so a sentence at the border is not lost.")
    r.sql("scripts/rag/02_build_vector_table.py", "def split", "rows = []", size=8)
    r.sql("scripts/rag/02_build_vector_table.py", "for start in range(0, len(rows), 64)", "print(\"rows in openGauss", size=8)
    r.p("{ragtable} confirms that all 17,628 records were inserted. {ragsearch} tests the index with a search.")
    r.picture(SHOT + "15_rag_table.png", "ragtable", "The vector table with its indexes, holding 17,628 passages from 645 articles")
    r.picture(SHOT + "16_rag_search.png", "ragsearch", "The five passages nearest to the first passage about Halley’s Comet. The plan uses the HNSW index.")

    r.h2("6.3 RAG pipeline")
    r.p("{ragflow} shows the whole path from question to answer.", keep=True)
    r.picture("diagrams/04_rag_flow.png", "ragflow", "RAG workflow", height=15)
    r.p("The language model is deepseek-r1:1.5b [9], a small model that fits on a laptop. For each question the script asks it twice: once "
        "with the three nearest passages from openGauss, and once with only the question. "
        "Both models are called through the local Ollama API:", keep=True)
    r.sql("scripts/rag/common.py", "def ollama", "def run_sql", size=8)
    r.p("The question script uses these functions:", keep=True)
    r.sql("scripts/rag/03_ask.py", "# 1. Question", "print(\"Question:\"", size=8)
    for n, label, text in ((17, "ans1", "Halley’s Comet"), (18, "ans2", "the richest person in 2018"), (19, "ans3", "the home run record")):
        r.picture(SHOT + f"{n}_rag_answer{n - 16}.png", label, f"Answers with and without retrieval: {text}")
    r.p("{answers} compares the answers in {ans1}, {ans2} and {ans3} with the correct ones.", keep=True)
    r.table("answers", "Answers compared with the correct answer", ["Question", "Correct", "Without retrieval", "With retrieval"], [
        ["when is halley’s comet coming around again", "mid-2061", seen("a1_without", "17_rag_answer1.png"), seen("a1_with", "17_rag_answer1.png")],
        ["who has the most money in the world in 2018", "Jeff Bezos", seen("a2_without", "18_rag_answer2.png"), seen("a2_with", "18_rag_answer2.png")],
        ["what is the mlb single season homerun record", "73", seen("a3_without", "19_rag_answer3.png"), seen("a3_with", "19_rag_answer3.png")]],
        [4.8, 2.4, 4.4, 4.4], size=9.5)
    r.p("The comet question shows what retrieval adds. Without passages the model knows only that the comet returns about every 76 years. "
        "With passages it gives the year 2061.")
    r.p("The other two show the limits. For the richest person, the passages list Jeff Bezos first, but the small model does not "
        "always read them correctly. We asked five times with the same passages and the same settings: it answered Jeff "
        "Bezos four times and Bill Gates once. For the home run record, the right article was found, but not the right part of it. The number 73 is "
        "in passage 7, and the search returned passages 0, 3 and 5. The model then gave an older record from those passages.")

    r.h2("6.4 Evaluation")
    r.p("We drew 100 of the 2,477 questions at random and searched for each one in two ways: vector search, and BM25 full-text search, "
        "which openGauss also has. A result is right if it comes from the article that the dataset names. No question "
        "was used to build the index. {scores} is the output of the script, and {metrics} explains each measure.")
    r.picture(SHOT + "20_rag_scores.png", "scores", "Scores on 100 questions", width=14)
    r.table("metrics", "Search quality on 100 questions", ["Measure", "Meaning", "Vector", "BM25"], [
        ["Recall@5", "Share of questions with a right passage in the first 5", "0.95", "0.93"],
        ["MRR", "How near the top the first right passage is (1 = always first)", "0.89", "0.80"],
        ["NDCG@10", "How good the order of the first 10 is (1 = perfect)", "0.67", "0.55"],
        ["Median time", "Time for one search in openGauss", "1.8 ms", "2.6 ms"]], [2.7, 8.1, 2.5, 2.5], right=(2, 3))
    r.p("Vector search is better on all three quality measures. "
        "The search times change from run to run. Here vector search was quicker, but in an earlier run it took 1.6 ms and BM25 0.9 ms. "
        "Both are too fast for a user to notice.")
    r.p("**Which questions favour which method**", keep=True)
    r.bullets([
        "**Vector search** wins when the question and the article use different words. Examples are “who has the most money in the world in "
        "2018” and “what is the mlb single season homerun record”, where the article writes “Major League Baseball” and “home run”. BM25 did not find "
        "either article in its first ten results.",
        "**BM25** wins when the question contains the exact words of the article. For “where were the last 4 world cups held” it found the "
        "article “FIFA World Cup hosts” in second place, and vector search did not find it in the first ten."])
    r.p("**Failure case.** For “where was the last world cup tournament held”, the right article is “FIFA World Cup hosts”. Vector search "
        "returned articles about the 2002, 1994 and 2006 tournaments ({fail}). They are about the same subject, but do not answer “the last”. Every "
        "World Cup article has a similar meaning, so their distances are almost the same: 0.862, 0.879 and 0.882. BM25 found the right article in second "
        "place ({bm25}).", keep=True)
    r.picture(SHOT + "21_rag_failure.png", "fail", "Vector search returns single tournaments instead of the list of hosts")
    r.picture(SHOT + "22_rag_bm25.png", "bm25", "BM25 finds the right article for the same question")
    r.p("**What we would improve**", keep=True)
    r.bullets([
        "**Hybrid search.** Vector search missed 5 of the 100 articles in its first five results and BM25 missed 7, but only 2 were missed by both. "
        "Combining the two lists could find up to 98.",
        "**Reranking.** A second model could compare the question with the first 20 passages and choose the best three. This would help with the "
        "home run question, where the right article was found but the wrong passages were used.",
        "**A stricter measure.** Our scores check the article, not the passage. The home run question counts as a success in Recall@5 although "
        "the answer was not in the passages given to the model. Scoring passages would show this."])


# Each member writes their own. A name without an entry stays marked in the report.
REFLECTIONS = {"Hadi Abdulla": [
    "I led Task 1, Tasks 2.1 and 2.2, and the SQL in Tasks 4.1 to 4.7. I used generative AI for much of the code, then ran "
    "the queries on my laptop and checked the results.",
    "Our hardest design decision was what counts as one order, because the JD.com data has no order number. We treated one user "
    "at one time as one basket and kept one row for each item line. This matters because 96,992 of the 790,148 baskets mix top "
    "categories, so one row per basket would give wrong category revenue.",
    "If I redid one part without generative AI, I would redo the ERD. I would draw it from the raw files first and find the "
    "links between the three category levels myself, because the first version kept all three levels in one table and broke 3NF.",
    "One step where AI was wrong was the date dimension. Its first version had 31 public holidays and missed 30 and 31 December "
    "2018, which belong to the 2019 New Year holiday. We corrected it to 33 and ran the holiday comparison again."]}
CONTRIBUTIONS = {"Hadi Abdulla":
    "Led the project and did most of the implementation.\n"
    "**Task 1:** chose the JD.com dataset, described the business processes and prepared the 3NF design, including the hand-drawn "
    "ERD sketch.\n"
    "**Tasks 2.1 and 2.2:** selected the business process, declared the grain and completed the grain worksheet.\n"
    "**Tasks 4.1 to 4.7:** ran and tested the stored procedure, trigger, function, complex query, ROLLUP, view and window query.\n"
    "**Also:** set up openGauss on my laptop, ran the ETL checks, storage comparison, optimisation tests and RAG scripts, took the "
    "report screenshots, managed the GitHub repository and assembled the report.\n"
    "Generative AI supported the coding, diagrams and writing, and I ran the queries to check the results."}


def task7(r):
    r.h1("Task 7: Reflections and Contribution")
    r.h2("7.1 Individual reflections")
    for name, number in MEMBERS:
        r.h3(f"{name} ({number})")
        for text in REFLECTIONS.get(name, [f"[[Reflection of {name}]]"]):
            r.p(text)
    r.h2("7.2 Contribution statement")
    r.p("We declare that the work below was done by each member, and that every member can run and explain it.")
    r.p("The scripts, diagrams and results are in the group’s Git repository: https://github.com/Matrified/Advanced-Database-G2")
    r.table("contribution", "Contribution of each member", ["Name and student ID", "Contribution", "Signature", "Date"],
            [[f"{name}\n{number}", CONTRIBUTIONS.get(name, f"[[Contribution of {name}]]") + "\n", "", ""] for name, number in MEMBERS],
            [2.9, 8.2, 3.0, 1.9])


def references(r):
    r.h1("References")
    for n, text in enumerate((
            "W. Chen, Y. Gu, Z. Ren, X. He, H. Xie, T. Guo, D. Yin and Y. Zhang, “Semi-supervised User Profiling with Heterogeneous Graph "
            "Attention Networks,” in Proc. 28th Int. Joint Conf. Artificial Intelligence (IJCAI), 2019, pp. 2116–2122, doi: 10.24963/ijcai.2019/293.",
            "Y. Gu, “IJCAI2019_HGAT: JD IJCAI19 dataset,” GitHub. https://github.com/guyulongcs/IJCAI2019_HGAT (accessed 26 Dec. 2026).",
            "General Office of the State Council of China, “Notice on the arrangement of public holidays in 2018,” No. 12, 2017. [In Chinese]. "
            "https://zwgk.mct.gov.cn/zfxxgkml/scgl/202012/t20201213_919357.html (accessed 26 Dec. 2026).",
            "General Office of the State Council of China, “Notice on the arrangement of public holidays in 2019,” No. 15, 2018. [In Chinese]. "
            "https://www.gjxfj.gov.cn/gjxfj/fgwj/gwywj/webinfo/2018/12/1590610496148873.htm (accessed 26 Dec. 2026).",
            "T. Kwiatkowski et al., “Natural Questions: A Benchmark for Question Answering Research,” Transactions of the Association for "
            "Computational Linguistics, vol. 7, pp. 453–466, 2019, doi: 10.1162/tacl_a_00276.",
            "orgrctera, “uda_nq_qa,” Hugging Face. https://huggingface.co/datasets/orgrctera/uda_nq_qa (accessed 27 Dec. 2026).",
            "openGauss, “openGauss Documentation.” https://docs.opengauss.org/en/ (accessed 27 Dec. 2026).",
            "Ollama, “all-minilm.” https://ollama.com/library/all-minilm (accessed 27 Dec. 2026).",
            "Ollama, “deepseek-r1.” https://ollama.com/library/deepseek-r1 (accessed 27 Dec. 2026)."), start=1):
        p = r.doc.add_paragraph()
        p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Cm(1), Cm(-1)
        p.paragraph_format.tab_stops.add_tab_stop(Cm(1))
        r.write(p, f"[{n}]\t{text}", 10.5)


def appendix(r):
    r.h1("Appendix: Teamwork Evidence")
    r.h2("A.1 Meeting record")
    r.picture(SHOT + "meeting.png", "meeting", "Online group meeting")
    r.h2("A.2 Git commit history")
    r.picture(SHOT + "github_commits.png", "github", "The commits page on GitHub")


def build():
    r = Report()
    first = r.doc.sections[0]
    first.different_first_page_header_footer = True
    p = first.header.paragraphs[0]
    p.add_run("CIT6234 Advanced Database, Assignment 1, Group G2 TT1L").font.size = Pt(9)
    p = first.footer.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r.field(p, "PAGE", "1")
    for part in (cover, contents, task1, task2, task3, task4, task5, task6, task7, references, appendix):
        part(r)
    for section in r.doc.sections[1:]:
        section.different_first_page_header_footer = False
    r.doc.core_properties.title = "CIT6234 Assignment 1: A Sales Data Warehouse for JD.com Orders in openGauss"
    r.doc.core_properties.author = "Group G2 TT1L"
    r.doc.core_properties.comments = ""
    return r


if __name__ == "__main__":
    build()                       # the first pass only finds the figure and table numbers
    missing.clear()
    report = build()
    if OUT.exists():
        backup = OUT.parent / "backup"; backup.mkdir(exist_ok=True)
        shutil.copy2(OUT, backup / f"{OUT.stem}_{time.strftime('%Y%m%d_%H%M%S')}.docx")
    report.doc.save(OUT)
    print("saved:", OUT.name, " figures:", report.count["Figure"], " tables:", report.count["Table"])
    print("still missing:", len(set(missing)))
    for item in dict.fromkeys(missing):
        print("  ", item)
