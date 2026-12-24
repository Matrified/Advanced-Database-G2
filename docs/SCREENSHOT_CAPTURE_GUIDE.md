# Screenshot Capture Guide - CIT6234 Assignment 1 (G2 TT1L)

Every screenshot needed by the report, in report order: S01-S31. The report has a visible 'SCREENSHOT STILL NEEDED' box for each one. When you save a file with the exact filename into `evidence/selected/` and rebuild, the box is replaced by the screenshot automatically.

## Before you start

1. Start the database container: open **Docker Desktop** (or run `docker start og7e`). Check it is up: `docker ps` shows `og7e` with status `Up`.
2. Open **Git Bash** in the project folder (right-click the project folder, 'Open Git Bash here'). The project folder is `C:\Users\hadia\Desktop\CLASSWORK\2630  (Current Classwork)\Advanced Database\Assignment 1`.
3. Check a command works once: `bash scripts/etl/gsql_run.sh sql/etl/03_verify.sql logs/etl_verify.out` should finish without an error.
4. Keep the window at least 120 characters wide (maximise PowerShell) so tables are not wrapped.
5. Save each screenshot as PNG into `evidence/selected/` with the exact filename. Keep the original if you edit it; do not alter the output itself.
6. Passwords: never include a password in a screenshot. The gsql commands use the local `omm` socket, so no password is shown.

## Capture method (Windows)

1. Open the application named in the item (PowerShell, Git Bash, Docker gsql, browser, or camera).
2. Run the exact command shown (copy-paste it).
3. Wait until the output is complete; scroll so the command line and the result are both visible.
4. Press **Win + Shift + S**, drag a rectangle around the terminal area with the command and result.
5. Open **Paint**, press **Ctrl + V**, then **File > Save as > PNG** with the exact filename below.
6. Put the file in `evidence/selected/` (and keep a copy in `evidence/raw/`).
7. Rebuild the report and check the figure: see `docs/FINAL_SUBMISSION_CHECKLIST.md` step 4.

## Which screenshots cannot be automated

`S02` (hand-drawn ERD photo), `S05` (handwritten grain worksheet photo) and `S31` (signed statement) must be made by the group on paper. The rest are computer screenshots that you capture with the steps above. (An automatic capture attempt from a script was not possible in this session because the scripted shell has no visible desktop window.)

---

## S01 - Dataset source page (JD.com IJCAI 2019)

**Filename:** `S01_task1_source_page.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Case study selection: source and link (Task 1.1).
- **Application:** Web browser (Edge or Chrome).
- **Database:** Not applicable.
- **Preparation:** Internet connection. Repository page: https://github.com/guyulongcs/IJCAI2019_HGAT and paper page https://www.ijcai.org/proceedings/2019/293
- **Exact command or SQL (copy-paste):**

```bash
Open https://github.com/guyulongcs/IJCAI2019_HGAT in the browser; show the README section that describes the JD.com user behaviour dataset (user_info, user_order, user_click, item_info). Optional second tab: the IJCAI 2019 paper page.
```

- **Execution location:** Web browser.
- **Expected result (example):** GitHub repository page of guyulongcs/IJCAI2019_HGAT with the dataset description and file names visible. Example title: 'IJCAI2019_HGAT' and README text about the JD dataset.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. Browser address bar with the URL, the repository name and the dataset description in the README.
- **Report placement:** Task 1, Section 1.1 (Data source and link).
- **Figure caption:** Figure N: JD.com IJCAI 2019 dataset source page (GitHub repository guyulongcs/IJCAI2019_HGAT) (the number is added automatically by the builder).
- **Verification before you tick it done:** URL is readable; the page text names user_order / user_info / item_info.

## S02 - Hand-drawn initial brainstorming ERD (genuine group photo)

**Filename:** `S02_task1_initial_brainstorm.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Initial brainstorming ERD photo (group evidence) (Task 1.3).
- **Application:** Physical paper + phone/camera.
- **Database:** Not applicable.
- **Preparation:** Print docs/worksheets/S03_brainstorm_sketch_plan.pdf (A4 landscape) as the layout guide. Have a blank A4 sheet, pen and the group present. Follow docs/MANUAL_EVIDENCE_GUIDE.md section 1. Write the real date of the session on the paper.
- **Exact command or SQL (copy-paste):**

```bash
Draw the sketch by hand: USER, BASKET, BASKET_LINE, ITEM, CATEGORY, plus the dashed USER_BEHAVIOUR idea; PK/FK notes, 1:N lines, the note 'no order id -> basket = user + timestamp'. Photograph the paper from above in good light.
```

- **Execution location:** Paper and camera/phone. Transfer the photo to the PC and open it to check readability before saving..
- **Expected result (example):** A clear photo of your own hand-drawn ERD on one A4 sheet with all five entity boxes, relationship lines (1:N) and the date written by hand.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. The whole sheet inside the photo, handwriting readable, real date visible, no other people's private details.
- **Report placement:** Task 1, Section 1.3 (Brainstorming hand-drawn).
- **Figure caption:** Figure N: Hand-drawn brainstorming ERD made by the group before the final model (the number is added automatically by the builder).
- **Verification before you tick it done:** Genuine photo of your paper (not a screenshot or computer drawing); real session date; five boxes and lines readable.

## S03 - Dataset profile and row counts

**Filename:** `S03_task1_source_row_counts.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Case study selection: row counts (Task 1.1).
- **Application:** Open Windows PowerShell. Run: cd "C:\Users\hadia\Desktop\CLASSWORK\2630  (Current Classwork)\Advanced Database\Assignment 1"  (or open Git Bash in the project folder)..
- **Database:** Not applicable (reads data/metadata/profile_jd.json).
- **Preparation:** The file data/metadata/profile_jd.json already exists (created by scripts/cleaning profiling).
- **Exact command or SQL (copy-paste):**

```bash
Get-Content data/metadata/profile_jd.json
```

- **Execution location:** Windows PowerShell / Git Bash.
- **Expected result (example):** JSON profile of the source files with row counts, for example user_order 1,458,498 rows, user_info 100,000 rows, item_info 6,882,866 lines, user_click 52,983,323 rows, date range 2018-02-18 to 2019-02-18.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. The command line and the JSON keys with the row counts and date range.
- **Report placement:** Task 1, Section 1.1 (Dataset description).
- **Figure caption:** Figure N: Dataset profile: source files, row counts and date range (data/metadata/profile_jd.json) (the number is added automatically by the builder).
- **Verification before you tick it done:** Numbers match the report: 1,458,498 user_order rows, 100,000 users, 6,882,866 item lines.

## S04 - All 31 public holidays in dim_date

**Filename:** `S04_task2_dim_date_holidays.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Date dimension: 10+ public holidays (Task 2.3).
- **Application:** openGauss gsql through Docker container og7e (run the gsql_run.sh command from Git Bash).
- **Database:** openGauss 7.0.0-RC3, container og7e, database cit6234, schema public, user omm.
- **Preparation:** Container og7e is running (docker start og7e). Database cit6234 is loaded.
- **Exact command or SQL (copy-paste):**

```bash
bash scripts/etl/gsql_run.sh sql/analytical_queries/01_date_dimension_checks.sql logs/task2_date_dimension.out ; tail -n 45 logs/task2_date_dimension.out
```

- **Execution location:** Git Bash (gsql through docker exec og7e) or openGauss gsql directly.
- **Expected result (example):** SELECT date_key, full_date, day_name, quarter, holiday_name FROM dim_date WHERE is_holiday = TRUE ORDER BY full_date; returns 31 rows (10+ required), e.g. 20180101 Spring Festival (元旦), 20180215 Spring Festival, 20180405 Qingming, 20181001 National Day.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. The full-width table header and the 31 holiday rows (or at least the first 15 rows plus the '(31 rows)' count line).
- **Report placement:** Task 2, Section 2.3 (Date dimension).
- **Figure caption:** Figure N: Output of SELECT * FROM dim_date WHERE is_holiday = TRUE (31 holiday rows) (the number is added automatically by the builder).
- **Verification before you tick it done:** Row count line shows 31 rows; holiday_name column is not null for every row.

## S05 - Handwritten grain worksheet (genuine group photo)

**Filename:** `S05_task2_grain_worksheet.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Handwritten grain worksheet photo (Task 2.2).
- **Application:** Physical paper + phone/camera.
- **Database:** Not applicable.
- **Preparation:** Print docs/worksheets/S04_grain_worksheet_blank.pdf (A4 portrait). Read docs/MANUAL_EVIDENCE_GUIDE.md section 2 and the typed answers PDF. Write the four answers by hand on the printed sheet.
- **Exact command or SQL (copy-paste):**

```bash
Write by hand: (1) grain sentence, (2) what is lost at a higher aggregation, (3) estimated row count 1,458,161, (4) non-additive fact unit_price. Photograph the complete sheet from above.
```

- **Execution location:** Paper and camera/phone.
- **Expected result (example):** Clear photo of the printed worksheet with your own handwriting in all four fields, the group name G2 TT1L, your name and the real date.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. All four questions and handwritten answers, full page inside the frame.
- **Report placement:** Task 2, Section 2.2 (Handwritten worksheet).
- **Figure caption:** Figure N: Handwritten grain worksheet completed by the group (grain answer, lost detail, row counts) (the number is added automatically by the builder).
- **Verification before you tick it done:** Genuine handwriting; four fields answered; row count 1,458,161; genuine date.

## S06 - Holiday vs weekday vs weekend order volume

**Filename:** `S06_task2_holiday_vs_weekday.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Holiday vs weekday volume comparison (Task 2.3).
- **Application:** Open Windows PowerShell. Run: cd "C:\Users\hadia\Desktop\CLASSWORK\2630  (Current Classwork)\Advanced Database\Assignment 1"  (or open Git Bash in the project folder)..
- **Database:** Reads logs/task2_date_dimension.out (produced by gsql).
- **Preparation:** logs/task2_date_dimension.out exists after running the Task 2.3 check script.
- **Exact command or SQL (copy-paste):**

```bash
Select-String -Path logs/task2_date_dimension.out -Pattern 'Public holiday','Ordinary weekday','Weekend' -Context 2,2
```

- **Execution location:** Windows PowerShell.
- **Expected result (example):** Three rows: Public holiday (31 days) 3,422.3 lines/day, Ordinary weekday 4,003.6, Weekend 4,119.2, and the difference -14.5 % vs weekday.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. The three day-type rows with order lines per day and the holiday difference row.
- **Report placement:** Task 2, Section 2.3 (Holiday vs weekday).
- **Figure caption:** Figure N: Holiday vs weekday vs weekend order volume comparison output (the number is added automatically by the builder).
- **Verification before you tick it done:** Values match logs/task2_date_dimension.out: 3,422.3 / 4,003.6 / 4,119.2, -14.5 %.

## S07 - Column-store table description

**Filename:** `S07_task2_column_store_ddl.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Column-store DDL proof (\d+) (Task 2.5).
- **Application:** openGauss gsql through Docker container og7e (run the gsql_run.sh command from Git Bash).
- **Database:** openGauss 7.0.0-RC3, container og7e, database cit6234, schema public, user omm.
- **Preparation:** Tables exist in cit6234. Use a terminal at least 120 characters wide.
- **Exact command or SQL (copy-paste):**

```bash
docker exec -it og7e bash -c 'su - omm -c "gsql -d cit6234 -p 5432 -c \"\d+ fact_order_line\""'
```

- **Execution location:** Git Bash (docker exec og7e, gsql as omm).
- **Expected result (example):** gsql \d+ output for fact_order_line: column list (date_key, time_key, user_key, item_key, quantity, unit_price, gross_amount, year_month) plus the table footer showing storage type 'ORIENTATION=COLUMN' / 'COLUMN' and compression.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. The table name, the column list and the footer line that shows column-store orientation.
- **Report placement:** Task 2, Section 2.5 (Column-store DDL).
- **Figure caption:** Figure N: openGauss \d+ output showing column-store fact table (the number is added automatically by the builder).
- **Verification before you tick it done:** The footer clearly shows column orientation; all 8 columns visible.

## S08 - Raw JD user_order rows with truncated timestamp

**Filename:** `S08_task3_raw_problem.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Raw data quality problem rows (Task 3.2).
- **Application:** Git Bash.
- **Database:** Reads raw file data/raw/JD_IJCAI 19/user_order (no database).
- **Preparation:** Original raw files are in data/raw/JD_IJCAI 19/ (read-only).
- **Exact command or SQL (copy-paste):**

```bash
head -n 4 "data/raw/JD_IJCAI 19/user_order" ; echo '--- raw rows with truncated time ---' ; grep -n '2018-06-17 15:25:' "data/raw/JD_IJCAI 19/user_order" | head -n 3
```

- **Execution location:** Git Bash (or PowerShell: Get-Content -TotalCount 4).
- **Expected result (example):** Raw pipe-separated rows: user_id|item_id|quantity|datetime|date, with rows showing the time '2018-06-17 15:25:' (missing seconds) and the date-only order_date.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. At least 3 raw data rows and one truncated timestamp row.
- **Report placement:** Task 3, Section 3.2 (Part 1 raw data).
- **Figure caption:** Figure N: Raw JD user_order rows showing the truncated timestamp 2018-06-17 15:25: (the number is added automatically by the builder).
- **Verification before you tick it done:** Raw rows are unedited; the truncated timestamp is visible.

## S09 - Reject log, fix log and cleaning summary

**Filename:** `S09_task3_reject_log.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Reject/fix error log and counts (Task 3.2).
- **Application:** Git Bash.
- **Database:** Reads data/rejected/*.csv and data/metadata/clean_summary.json.
- **Preparation:** Cleaning script already ran and produced these files.
- **Exact command or SQL (copy-paste):**

```bash
head -n 6 data/rejected/reject_log.csv ; echo '--- fix log ---' ; head -n 4 data/rejected/fix_log.csv ; echo '--- summary ---' ; cat data/metadata/clean_summary.json
```

- **Execution location:** Git Bash.
- **Expected result (example):** reject_log.csv rows (337 DUPLICATE_ORDER_ROW + 98 MALFORMED_QUOTE records = 435 rows), fix_log.csv rows with issue TRUNCATED_SECONDS_FIXED, and clean_summary.json totals: 12,005 fixed timestamps, 1,458,161 cleaned rows.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. Log column headers, a few sample rows of each log and the summary counts.
- **Report placement:** Task 3, Section 3.2 (Part 2 logs).
- **Figure caption:** Figure N: Reject log and fix log with issue codes and raw values (reject_log.csv, fix_log.csv) (the number is added automatically by the builder).
- **Verification before you tick it done:** Counts match: 435 rejected rows, 12,005 fixes, 1,458,161 clean rows.

## S10 - Cleaned staging rows after the fixes

**Filename:** `S10_task3_cleaned_rows.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Cleaned data rows (Task 3.2).
- **Application:** Git Bash.
- **Database:** Not applicable (reads data/cleaned/stg_order.csv).
- **Preparation:** data/cleaned/stg_order.csv exists after cleaning.
- **Exact command or SQL (copy-paste):**

```bash
head -n 6 data/cleaned/stg_order.csv ; grep -n '2018-06-17 15:25:00' data/cleaned/stg_order.csv | head -n 2
```

- **Execution location:** Git Bash.
- **Expected result (example):** Cleaned order rows with columns user_id,item_id,quantity,order_datetime,order_date,order_hour,src_line, correct timestamps (e.g. 2018-06-17 15:25:00) and positive quantities.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. Header line and 4-6 cleaned rows, including one fixed timestamp row.
- **Report placement:** Task 3, Section 3.2 (Part 3 cleaned data).
- **Figure caption:** Figure N: Cleaned staging rows (data/cleaned/stg_order.csv) after the fixes (the number is added automatically by the builder).
- **Verification before you tick it done:** Header columns visible; truncated timestamp is now 2018-06-17 15:25:00.

## S11 - ETL verification queries output

**Filename:** `S11_task3_etl_verify.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves ETL verification: counts, orphans, date range (Task 3.3).
- **Application:** openGauss gsql through Docker container og7e (run the gsql_run.sh command from Git Bash).
- **Database:** openGauss 7.0.0-RC3, container og7e, database cit6234, schema public, user omm.
- **Preparation:** Warehouse loaded. logs/etl_verify.out exists.
- **Exact command or SQL (copy-paste):**

```bash
bash scripts/etl/gsql_run.sh sql/etl/03_verify.sql logs/etl_verify.out ; cat logs/etl_verify.out
```

- **Execution location:** Git Bash (gsql via docker exec og7e).
- **Expected result (example):** Row-count reconciliation (staging 1,458,161 = fact 1,458,161), four orphan checks all 0 (orphan_dim_date, orphan_dim_time, orphan_dim_user, orphan_dim_item), date range 20180218 to 20190218, dimension counts and total gross amount 329,628,822.65.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. The verification query results with the count table, the four zero orphan rows and the date-range row.
- **Report placement:** Task 3, Section 3.3 (Verification queries).
- **Figure caption:** Figure N: Verification outputs: row count reconciliation, orphan checks 0, date range 20180218-20190218 (the number is added automatically by the builder).
- **Verification before you tick it done:** All orphan results are 0; staging count equals fact count.

## S12 - Stored procedure sp_monthly_category_report output

**Filename:** `S12_task4_sp_output.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Stored procedure output (Task 4.1).
- **Application:** openGauss gsql through Docker container og7e (run the gsql_run.sh command from Git Bash).
- **Database:** openGauss 7.0.0-RC3, container og7e, database cit6234, schema public, user omm.
- **Preparation:** Procedure sp_monthly_category_report and table report_monthly_category exist.
- **Exact command or SQL (copy-paste):**

```bash
bash scripts/etl/gsql_run.sh sql/procedures/02_call_sp_monthly_category_report.sql logs/task4_1_call_sp.out ; cat logs/task4_1_call_sp.out
```

- **Execution location:** Git Bash (gsql via docker exec og7e).
- **Expected result (example):** CALL sp_monthly_category_report(201811, 1000000); followed by SELECT output with 5 rows: 家用电器 11,974,338.31; 电脑、办公 6,643,046.86; 手机通讯 4,208,295.32; 食品饮料 3,112,087.58; 母婴 2,551,569.02.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. The CALL line and the 5-row result table with headers.
- **Report placement:** Task 4, Section 4.1.
- **Figure caption:** Figure N: Stored procedure output: report_monthly_category rows for November 2018 (the number is added automatically by the builder).
- **Verification before you tick it done:** Five rows, top value 11,974,338.31, order sorted by revenue.

## S13 - Trigger before, after and rollback

**Filename:** `S13_task4_trigger.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Trigger before/after demonstration (Task 4.2).
- **Application:** openGauss gsql through Docker container og7e (run the gsql_run.sh command from Git Bash).
- **Database:** openGauss 7.0.0-RC3, container og7e, database cit6234, schema public, user omm.
- **Preparation:** Trigger trg_flag_large_order, table order_audit_log and oltp_basket_line exist.
- **Exact command or SQL (copy-paste):**

```bash
bash scripts/etl/gsql_run.sh sql/triggers/02_demo_trigger.sql logs/task4_2_demo_trigger.out ; cat logs/task4_2_demo_trigger.out
```

- **Execution location:** Git Bash (gsql via docker exec og7e).
- **Expected result (example):** Before: 0 audit rows for the test basket. After inserting 150 units: FLAGGED_FOR_REVIEW audit row. Inserting 600 units: ERROR 'Order line quantity 600 is above the 500 unit limit...'. After ROLLBACK: 0 rows for the test basket.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. The ERROR line and the three result rows (before 0, FLAGGED_FOR_REVIEW, rollback 0).
- **Report placement:** Task 4, Section 4.2.
- **Figure caption:** Figure N: Trigger demo: before (0 rows), after 150-unit insert (FLAGGED_FOR_REVIEW), 600-unit insert blocked, rollback 0 (the number is added automatically by the builder).
- **Verification before you tick it done:** Error message visible; audit row present; rollback leaves 0 rows.

## S14 - Function fn_item_performance output

**Filename:** `S14_task4_function.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves User-defined function output (Task 4.3).
- **Application:** openGauss gsql through Docker container og7e (run the gsql_run.sh command from Git Bash).
- **Database:** openGauss 7.0.0-RC3, container og7e, database cit6234, schema public, user omm.
- **Preparation:** Function fn_item_performance exists.
- **Exact command or SQL (copy-paste):**

```bash
bash scripts/etl/gsql_run.sh sql/functions/02_run_fn_item_performance.sql logs/task4_3_run_fn.out ; cat logs/task4_3_run_fn.out
```

- **Execution location:** Git Bash (gsql via docker exec og7e).
- **Expected result (example):** 8 rows: item_id, units_sold, order_lines, demand_label (Best seller / Steady seller / Slow mover). Example top row 2922989 | 2126 | 1172 | Best seller.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. The SELECT with fn_item_performance(...) and the rows with the demand_label column.
- **Report placement:** Task 4, Section 4.3.
- **Figure caption:** Figure N: User-defined function fn_item_performance output for the 8 best-selling items (the number is added automatically by the builder).
- **Verification before you tick it done:** demand_label values are readable; 8 rows shown.

## S15 - Complex query output (38 category rows, CASE segments)

**Filename:** `S15_task4_complex_query.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Complex query output (Task 4.4).
- **Application:** openGauss gsql through Docker container og7e (run the gsql_run.sh command from Git Bash).
- **Database:** openGauss 7.0.0-RC3, container og7e, database cit6234, schema public, user omm.
- **Preparation:** Warehouse tables loaded.
- **Exact command or SQL (copy-paste):**

```bash
bash scripts/etl/gsql_run.sh sql/analytical_queries/02_complex_query.sql logs/task4_4_complex_query.out ; head -n 22 logs/task4_4_complex_query.out
```

- **Execution location:** Git Bash (gsql via docker exec og7e).
- **Expected result (example):** Q4 2018 category rows with columns category, order_lines, units, revenue_cny, buyers, avg_listed_price, action_segment. Example 家用电器 22,854 | 26,450 | 25,332,802.36 | 13,967 | 1,044.34 | Invest - expand range.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. Column headers and the top 5-8 rows with the action_segment values, and the '(38 rows)' count line if possible.
- **Report placement:** Task 4, Section 4.4.
- **Figure caption:** Figure N: Complex query output: 38 category rows with CASE action segments (the number is added automatically by the builder).
- **Verification before you tick it done:** Top row 家用电器 25,332,802.36 Invest - expand range; 38 rows total in log.

## S16 - ROLLUP output with COALESCE subtotal labels

**Filename:** `S16_task4_rollup.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Advanced grouping output (Task 4.5).
- **Application:** openGauss gsql through Docker container og7e (run the gsql_run.sh command from Git Bash).
- **Database:** openGauss 7.0.0-RC3, container og7e, database cit6234, schema public, user omm.
- **Preparation:** Warehouse tables loaded.
- **Exact command or SQL (copy-paste):**

```bash
bash scripts/etl/gsql_run.sh sql/analytical_queries/03_advanced_grouping.sql logs/task4_5_grouping.out ; head -n 30 logs/task4_5_grouping.out
```

- **Execution location:** Git Bash (gsql via docker exec og7e).
- **Expected result (example):** Rows grouped by category with ROLLUP over price_band, labels 'All categories' and 'All price bands' instead of NULL, and the '(85 rows)' count at the end of the result.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. The labels 'All categories' / 'All price bands' in the first columns and a few subtotal rows.
- **Report placement:** Task 4, Section 4.5.
- **Figure caption:** Figure N: ROLLUP output: category x price-band rows with COALESCE subtotal labels (the number is added automatically by the builder).
- **Verification before you tick it done:** No raw NULL in label columns; subtotal labels present.

## S17 - View vw_monthly_category_revenue output and comment

**Filename:** `S17_task4_view.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves View output and comment (Task 4.6).
- **Application:** openGauss gsql through Docker container og7e (run the gsql_run.sh command from Git Bash).
- **Database:** openGauss 7.0.0-RC3, container og7e, database cit6234, schema public, user omm.
- **Preparation:** View vw_monthly_category_revenue created with COMMENT ON VIEW.
- **Exact command or SQL (copy-paste):**

```bash
bash scripts/etl/gsql_run.sh sql/analytical_queries/06_use_view.sql logs/task4_6_use_view.out ; cat logs/task4_6_use_view.out
```

- **Execution location:** Git Bash (gsql via docker exec og7e).
- **Expected result (example):** Query on pg_description showing the view comment (business question), then SELECT * FROM vw_monthly_category_revenue WHERE year_month = 201811 LIMIT 5 with November top-5 categories (家用电器 11,974,338.31 ...).
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. The comment text and the 5-row result table.
- **Report placement:** Task 4, Section 4.6.
- **Figure caption:** Figure N: View output and the COMMENT ON VIEW text from pg_description (the number is added automatically by the builder).
- **Verification before you tick it done:** Comment readable; five rows returned.

## S18 - LAG / RANK window function output

**Filename:** `S18_task4_window.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Window function output (Task 4.7).
- **Application:** openGauss gsql through Docker container og7e (run the gsql_run.sh command from Git Bash).
- **Database:** openGauss 7.0.0-RC3, container og7e, database cit6234, schema public, user omm.
- **Preparation:** Warehouse tables loaded.
- **Exact command or SQL (copy-paste):**

```bash
bash scripts/etl/gsql_run.sh sql/analytical_queries/05_window_function_growth.sql logs/task4_7_window.out ; head -n 28 logs/task4_7_window.out
```

- **Execution location:** Git Bash (gsql via docker exec og7e).
- **Expected result (example):** Top-5 categories per month with previous-month revenue, growth % and rank (65 rows). Example November 2018 食品饮料 growth +77.4 %, rank 4.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. Header row with prev_revenue, growth %, revenue_rank and rows showing growth values.
- **Report placement:** Task 4, Section 4.7.
- **Figure caption:** Figure N: Window function output: LAG previous-month revenue, growth % and RANK per month (the number is added automatically by the builder).
- **Verification before you tick it done:** Growth values and ranks visible; 65 rows in the log.

## S19 - EXPLAIN ANALYZE output, row-store table

**Filename:** `S19_task4_explain_row.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves EXPLAIN ANALYZE on row-store (Task 4.8).
- **Application:** Git Bash (reads saved log).
- **Database:** openGauss 7.0.0-RC3, container og7e, database cit6234, schema public, user omm.
- **Preparation:** Benchmark logs exist: logs/bench_row_run1.out (produced by scripts/etl/04_bench_storage.py).
- **Exact command or SQL (copy-paste):**

```bash
Get-Content logs/bench_row_run1.out
```

- **Execution location:** Windows PowerShell (or cat in Git Bash).
- **Expected result (example):** Three EXPLAIN (ANALYZE, TIMING ON) plans for Q1, Q2, Q3 on fact_order_line_row, each ending with 'Total runtime: ... ms' (Q1 about 398 ms, Q2 about 123 ms, Q3 about 755 ms).
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. The query label (Q1/Q2/Q3), plan lines and the Total runtime line.
- **Report placement:** Task 4, Section 4.8 (EXPLAIN ANALYZE evidence).
- **Figure caption:** Figure N: EXPLAIN ANALYZE output on the row-store table (Q1-Q3) (the number is added automatically by the builder).
- **Verification before you tick it done:** Total runtime lines visible for all three queries.

## S20 - EXPLAIN ANALYZE output, column-store table

**Filename:** `S20_task4_explain_column.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves EXPLAIN ANALYZE on column-store (Task 4.8).
- **Application:** Git Bash (reads saved log).
- **Database:** openGauss 7.0.0-RC3, container og7e, database cit6234, schema public, user omm.
- **Preparation:** logs/bench_column_run1.out exists.
- **Exact command or SQL (copy-paste):**

```bash
Get-Content logs/bench_column_run1.out
```

- **Execution location:** Windows PowerShell (or cat in Git Bash).
- **Expected result (example):** Plans for Q1, Q2, Q3 on fact_order_line_col with Total runtime lines (about 40 ms, 27 ms, 61 ms).
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. Query labels, plan lines, Total runtime values.
- **Report placement:** Task 4, Section 4.8 (EXPLAIN ANALYZE evidence).
- **Figure caption:** Figure N: EXPLAIN ANALYZE output on the column-store table (Q1-Q3) (the number is added automatically by the builder).
- **Verification before you tick it done:** Three Total runtime lines visible; values much lower than row-store.

## S21 - EXPLAIN ANALYZE output, MOT table

**Filename:** `S21_task4_explain_mot.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves EXPLAIN ANALYZE on MOT table (Task 4.8).
- **Application:** Git Bash (reads saved log).
- **Database:** openGauss 7.0.0-RC3, container og7e, database cit6234, schema public, user omm.
- **Preparation:** logs/bench_mot_run1.out exists.
- **Exact command or SQL (copy-paste):**

```bash
Get-Content logs/bench_mot_run1.out
```

- **Execution location:** Windows PowerShell (or cat in Git Bash).
- **Expected result (example):** Plans for Q1, Q2, Q3 on fact_order_line_mot with Total runtime lines (about 433 ms, 178 ms, 810 ms).
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. Query labels, plan lines, Total runtime values.
- **Report placement:** Task 4, Section 4.8 (EXPLAIN ANALYZE evidence).
- **Figure caption:** Figure N: EXPLAIN ANALYZE output on the MOT table (Q1-Q3) (the number is added automatically by the builder).
- **Verification before you tick it done:** Three Total runtime lines visible.

## S22 - Timing table saved by the benchmark script

**Filename:** `S22_task4_storage_table.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Storage benchmark timing table (Task 4.8).
- **Application:** Open Windows PowerShell. Run: cd "C:\Users\hadia\Desktop\CLASSWORK\2630  (Current Classwork)\Advanced Database\Assignment 1"  (or open Git Bash in the project folder)..
- **Database:** Not applicable (reads CSV).
- **Preparation:** evidence/benchmarks/task4_8_storage_times.csv exists.
- **Exact command or SQL (copy-paste):**

```bash
Import-Csv evidence/benchmarks/task4_8_storage_times.csv | Format-Table -AutoSize
```

- **Execution location:** Windows PowerShell.
- **Expected result (example):** Rows per query (Q1, Q2, Q3) x engine (row, column, mot) with run, total_runtime_ms; medians 398.26/40.33/433.23 (Q1), 123.29/27.46/177.92 (Q2), 754.56/60.61/810.32 (Q3).
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. The table with query, engine and total_runtime_ms columns.
- **Report placement:** Task 4, Section 4.8 (Measured execution time).
- **Figure caption:** Figure N: Timing table saved by the benchmark script (task4_8_storage_times.csv) (the number is added automatically by the builder).
- **Verification before you tick it done:** CSV name and values readable.

## S23 - EXPLAIN ANALYZE: baseline query

**Filename:** `S23_task5_explain_baseline.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Optimisation baseline EXPLAIN ANALYZE (Task 5).
- **Application:** Git Bash (reads saved log).
- **Database:** openGauss 7.0.0-RC3, container og7e, database cit6234, schema public, user omm.
- **Preparation:** logs/opt_baseline_run1.out exists.
- **Exact command or SQL (copy-paste):**

```bash
Get-Content logs/opt_baseline_run1.out
```

- **Execution location:** Windows PowerShell / Git Bash.
- **Expected result (example):** EXPLAIN ANALYZE of the Task 4.4 target query on fact_order_line (baseline, no index, no partition) with Total runtime near 2,855 ms.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. The plan and the Total runtime line.
- **Report placement:** Task 5, Section 5 (Measured results).
- **Figure caption:** Figure N: EXPLAIN ANALYZE: baseline query on fact_order_line (the number is added automatically by the builder).
- **Verification before you tick it done:** Total runtime visible and comparable to baseline median 2,854.93 ms.

## S24 - EXPLAIN ANALYZE: indexes only

**Filename:** `S24_task5_explain_indexes.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Optimisation: indexes only EXPLAIN ANALYZE (Task 5).
- **Application:** Git Bash (reads saved log).
- **Database:** openGauss 7.0.0-RC3, container og7e, database cit6234, schema public, user omm.
- **Preparation:** logs/opt_indexes_only_run1.out exists.
- **Exact command or SQL (copy-paste):**

```bash
Get-Content logs/opt_indexes_only_run1.out
```

- **Execution location:** Windows PowerShell / Git Bash.
- **Expected result (example):** Plan showing index scans (idx_fact_order_line_month etc.) and Total runtime near 2,948 ms.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. Index names in the plan and Total runtime line.
- **Report placement:** Task 5, Section 5 (Measured results).
- **Figure caption:** Figure N: EXPLAIN ANALYZE: indexes only (the number is added automatically by the builder).
- **Verification before you tick it done:** Index scan lines visible.

## S25 - EXPLAIN ANALYZE: partitions only

**Filename:** `S25_task5_explain_partitions.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Optimisation: partitions only EXPLAIN ANALYZE (Task 5).
- **Application:** Git Bash (reads saved log).
- **Database:** openGauss 7.0.0-RC3, container og7e, database cit6234, schema public, user omm.
- **Preparation:** logs/opt_partitions_only_run1.out exists.
- **Exact command or SQL (copy-paste):**

```bash
Get-Content logs/opt_partitions_only_run1.out
```

- **Execution location:** Windows PowerShell / Git Bash.
- **Expected result (example):** Plan on fact_order_line_part with partition pruning lines (Iterations, Selected Partitions 9..11) and Total runtime near 3,157 ms.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. Partition scan lines and Total runtime line.
- **Report placement:** Task 5, Section 5 (Measured results).
- **Figure caption:** Figure N: EXPLAIN ANALYZE: partitions only (the number is added automatically by the builder).
- **Verification before you tick it done:** Partition pruning lines visible.

## S26 - EXPLAIN ANALYZE: partitions + local indexes

**Filename:** `S26_task5_explain_both.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Optimisation: both EXPLAIN ANALYZE (Task 5).
- **Application:** Git Bash (reads saved log).
- **Database:** openGauss 7.0.0-RC3, container og7e, database cit6234, schema public, user omm.
- **Preparation:** logs/opt_both_run1.out exists.
- **Exact command or SQL (copy-paste):**

```bash
Get-Content logs/opt_both_run1.out
```

- **Execution location:** Windows PowerShell / Git Bash.
- **Expected result (example):** Plan showing partition pruning and local index scans, Total runtime near 2,896 ms.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. Partition lines, index names and Total runtime line.
- **Report placement:** Task 5, Section 5 (Measured results).
- **Figure caption:** Figure N: EXPLAIN ANALYZE: partitions + local indexes (the number is added automatically by the builder).
- **Verification before you tick it done:** Both partition lines and local index names visible.

## S27 - Optimisation timing table and query_dop supplement

**Filename:** `S27_task5_timing_table.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Optimisation timing table (Task 5).
- **Application:** Open Windows PowerShell. Run: cd "C:\Users\hadia\Desktop\CLASSWORK\2630  (Current Classwork)\Advanced Database\Assignment 1"  (or open Git Bash in the project folder)..
- **Database:** Not applicable (reads CSV).
- **Preparation:** evidence/benchmarks/task5_optimisation_times.csv and task5_dop_supplement.csv exist.
- **Exact command or SQL (copy-paste):**

```bash
Import-Csv evidence/benchmarks/task5_optimisation_times.csv | Format-Table -AutoSize ; Import-Csv evidence/benchmarks/task5_dop_supplement.csv | Format-Table -AutoSize
```

- **Execution location:** Windows PowerShell.
- **Expected result (example):** Stage rows baseline/indexes_only/partitions_only/both with total_runtime_ms; supplement rows indexed 404.27 ms and partitioned+indexed 287.08 ms with query_dop = 4.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. Both tables with stage/config and runtime columns.
- **Report placement:** Task 5, Section 5 (Measured results / query_dop).
- **Figure caption:** Figure N: Task 5 timing table and query_dop supplement (the number is added automatically by the builder).
- **Verification before you tick it done:** Stage names and runtimes readable.

## S28 - rag_documents count and index definitions

**Filename:** `S28_task6_rag_indexes.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Vector table row count and index list (Task 6.2).
- **Application:** openGauss gsql through Docker container og7e (run the gsql_run.sh command from Git Bash).
- **Database:** openGauss 7.0.0-RC3, container og7e, database cit6234, schema public, user omm.
- **Preparation:** Task 6 tables and indexes exist (sql/vector_rag).
- **Exact command or SQL (copy-paste):**

```bash
docker exec og7e bash -c 'su - omm -c "gsql -d cit6234 -p 5432 -c \"SELECT COUNT(*) FROM rag_documents;\" -c \"SELECT indexname, indexdef FROM pg_indexes WHERE tablename = '''rag_documents''';\""'
```

- **Execution location:** Git Bash (docker exec og7e).
- **Expected result (example):** COUNT(*) = 17,628 and two indexes: idx_rag_embedding_hnsw USING hnsw (embedding vector_l2_ops) WITH (m=16, ef_construction=64) and idx_rag_bm25 USING bm25 (content).
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. Count 17628 and both index definitions (vector_l2_ops and bm25).
- **Report placement:** Task 6, Section 6.2 (Vector setup).
- **Figure caption:** Figure N: Vector table row count (17,628) and index list: HNSW (vector_l2_ops) and BM25 (the number is added automatically by the builder).
- **Verification before you tick it done:** 17,628 rows; both index definitions readable.

## S29 - RAG demo answers with and without retrieval

**Filename:** `S29_task6_rag_examples.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves RAG answers with and without retrieval (Task 6.3).
- **Application:** Git Bash (reads evidence/rag/rag_examples.md).
- **Database:** Not applicable (saved evaluation output).
- **Preparation:** evidence/rag/rag_examples.md exists from scripts/rag/04_rag_demo.py. Ollama is not needed to view the saved file.
- **Exact command or SQL (copy-paste):**

```bash
Get-Content evidence/rag/rag_examples.md -TotalCount 60
```

- **Execution location:** Windows PowerShell / Git Bash (or open the file in Notepad).
- **Expected result (example):** Three questions with the gold answer, top retrieved chunk and two answers: same LLM without retrieval (wrong on Supreme Court size and Halley's Comet 2039) and with RAG (refuses when context lacks the answer; correct mid-2061 for Halley's Comet).
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. At least one full question block showing both answers side by side (without retrieval vs with RAG).
- **Report placement:** Task 6, Section 6.3.
- **Figure caption:** Figure N: RAG answers with and without retrieval (evidence/rag/rag_examples.md) (the number is added automatically by the builder).
- **Verification before you tick it done:** Both answer columns visible for at least one question.

## S30 - Retrieval evaluation metrics output

**Filename:** `S30_task6_eval_metrics.png`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Recall@5, MRR, NDCG@10 for vector and BM25 (Task 6.4).
- **Application:** Git Bash (reads evidence/rag/eval_metrics.json).
- **Database:** Not applicable (saved evaluation output).
- **Preparation:** evidence/rag/eval_metrics.json exists from scripts/rag/03_evaluate.py; logs/task6_eval.log has the printed metrics.
- **Exact command or SQL (copy-paste):**

```bash
Get-Content evidence/rag/eval_metrics.json
```

- **Execution location:** Windows PowerShell (or cat in Git Bash / open in Notepad).
- **Expected result (example):** JSON with questions_evaluated 100, vector: recall5 0.95, mrr 0.8903, ndcg10 0.6658, mean_query_ms 3.51; bm25: 0.93, 0.8004, 0.5544, mean_query_ms 1.64.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. The vector and bm25 metric blocks with all three values.
- **Report placement:** Task 6, Section 6.4.
- **Figure caption:** Figure N: Evaluation output: Recall@5, MRR and NDCG@10 for vector search and BM25 (the number is added automatically by the builder).
- **Verification before you tick it done:** Values match the report table.

## S31 - Signed contribution statement (all four members)

**Filename:** `S31_appendix_a_signed_statement.jpg`  |  **Save in:** `evidence/selected/`

- **Purpose:** proves Signed contribution statement (Task 7.2).
- **Application:** Physical paper + pen + camera/scanner.
- **Database:** Not applicable.
- **Preparation:** Print the Appendix A table from the report (page with 'Signed Contribution Statement'). Each member signs with their own signature and writes the date by hand.
- **Exact command or SQL (copy-paste):**

```bash
All four members sign and date the printed statement. Photograph or scan the signed page (JPG or PNG, clear and straight).
```

- **Execution location:** Paper, pen, camera/scanner.
- **Expected result (example):** Signed statement table with four names, four IDs, four handwritten signatures and dates.
- **Capture instructions:** Press Win + Shift + S, choose the window/rectangle that contains the command line AND the result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. No cropping of the result rows, no desktop clutter, no passwords visible. All four rows with signatures and dates; text readable.
- **Report placement:** Appendices, Appendix A.
- **Figure caption:** Figure N: Signed contribution statement from all four members (photo/scan) (the number is added automatically by the builder).
- **Verification before you tick it done:** Every member signed and dated; the four names/IDs match the cover.

---

## After the screenshots are saved

```bash
python -W ignore scripts/report/02_build_report.py
# copy report/final/G2_TT1L_Assignment 1_final.docx to "$LOCALAPPDATA/Temp/fcopy_final.docx"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/report/02b_update_toc.ps1 -doc "$LOCALAPPDATA/Temp/fcopy_final.docx" -out "$LOCALAPPDATA/Temp/fcopy_final_out.docx"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/report/export_pdf.ps1 -doc "$LOCALAPPDATA/Temp/fcopy_final_out.docx" -pdf "$LOCALAPPDATA/Temp/fcopy_plain.pdf"
```
Open the PDF and confirm that the placeholder box is gone and the screenshot is readable.
