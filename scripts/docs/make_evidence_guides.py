"""Generate evidence/evidence_register.csv and docs/SCREENSHOT_CAPTURE_GUIDE.md.

One source of truth (SHOTS below) for every screenshot: filename, command,
application, expected output, report placement and caption.
Run: python scripts/docs/make_evidence_guides.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PS = ("Open Windows PowerShell. Run: cd \"C:\\Users\\hadia\\Desktop\\CLASSWORK\\2630  "
      "(Current Classwork)\\Advanced Database\\Assignment 1\"  (or open Git Bash in the project folder).")
GL = "Git Bash in the project folder (or Windows PowerShell with the same bash command)."
GQL = "openGauss gsql through Docker container og7e (run the gsql_run.sh command from Git Bash)"
DB = "openGauss 7.0.0-RC3, container og7e, database cit6234, schema public, user omm"
CAPTURE = ("Press Win + Shift + S, choose the window/rectangle that contains the command line AND the "
           "result, then paste into Paint (Ctrl+V) and save as PNG with the exact filename below. "
           "No cropping of the result rows, no desktop clutter, no passwords visible.")

SHOTS = [
 dict(id="S01", task="1.1", rubric="Case study selection: source and link",
      title="Dataset source page (JD.com IJCAI 2019)", file="S01_task1_source_page.png",
      app="Web browser (Edge or Chrome)", db="Not applicable",
      prep="Internet connection. Repository page: https://github.com/guyulongcs/IJCAI2019_HGAT and paper page https://www.ijcai.org/proceedings/2019/293",
      cmd="Open https://github.com/guyulongcs/IJCAI2019_HGAT in the browser; show the README section that describes the JD.com user behaviour dataset (user_info, user_order, user_click, item_info). Optional second tab: the IJCAI 2019 paper page.",
      loc="Web browser",
      expected="GitHub repository page of guyulongcs/IJCAI2019_HGAT with the dataset description and file names visible. Example title: 'IJCAI2019_HGAT' and README text about the JD dataset.",
      visible="Browser address bar with the URL, the repository name and the dataset description in the README.",
      section="Task 1, Section 1.1 (Data source and link)", caption="JD.com IJCAI 2019 dataset source page (GitHub repository guyulongcs/IJCAI2019_HGAT)",
      verify="URL is readable; the page text names user_order / user_info / item_info."),
 dict(id="S02", task="1.3", rubric="Initial brainstorming ERD photo (group evidence)",
      title="Hand-drawn initial brainstorming ERD (genuine group photo)", file="S02_task1_initial_brainstorm.png",
      app="Physical paper + phone/camera", db="Not applicable",
      prep="Print docs/worksheets/S03_brainstorm_sketch_plan.pdf (A4 landscape) as the layout guide. Have a blank A4 sheet, pen and the group present. Follow docs/MANUAL_EVIDENCE_GUIDE.md section 1. Write the real date of the session on the paper.",
      cmd="Draw the sketch by hand: USER, BASKET, BASKET_LINE, ITEM, CATEGORY, plus the dashed USER_BEHAVIOUR idea; PK/FK notes, 1:N lines, the note 'no order id -> basket = user + timestamp'. Photograph the paper from above in good light.",
      loc="Paper and camera/phone. Transfer the photo to the PC and open it to check readability before saving.",
      expected="A clear photo of your own hand-drawn ERD on one A4 sheet with all five entity boxes, relationship lines (1:N) and the date written by hand.",
      visible="The whole sheet inside the photo, handwriting readable, real date visible, no other people's private details.",
      section="Task 1, Section 1.3 (Brainstorming hand-drawn)", caption="Hand-drawn brainstorming ERD made by the group before the final model",
      verify="Genuine photo of your paper (not a screenshot or computer drawing); real session date; five boxes and lines readable."),
 dict(id="S03", task="1.1", rubric="Case study selection: row counts",
      title="Dataset profile and row counts", file="S03_task1_source_row_counts.png",
      app=PS, db="Not applicable (reads data/metadata/profile_jd.json)",
      prep="The file data/metadata/profile_jd.json already exists (created by scripts/cleaning profiling).",
      cmd="Get-Content data/metadata/profile_jd.json",
      loc="Windows PowerShell / Git Bash",
      expected="JSON profile of the source files with row counts, for example user_order 1,458,498 rows, user_info 100,000 rows, item_info 6,882,866 lines, user_click 52,983,323 rows, date range 2018-02-18 to 2019-02-18.",
      visible="The command line and the JSON keys with the row counts and date range.",
      section="Task 1, Section 1.1 (Dataset description)", caption="Dataset profile: source files, row counts and date range (data/metadata/profile_jd.json)",
      verify="Numbers match the report: 1,458,498 user_order rows, 100,000 users, 6,882,866 item lines."),
 dict(id="S04", task="2.3", rubric="Date dimension: 10+ public holidays",
      title="All 31 public holidays in dim_date", file="S04_task2_dim_date_holidays.png",
      app=GQL, db=DB,
      prep="Container og7e is running (docker start og7e). Database cit6234 is loaded.",
      cmd="bash scripts/etl/gsql_run.sh sql/analytical_queries/01_date_dimension_checks.sql logs/task2_date_dimension.out ; tail -n 45 logs/task2_date_dimension.out",
      loc="Git Bash (gsql through docker exec og7e) or openGauss gsql directly",
      expected="SELECT date_key, full_date, day_name, quarter, holiday_name FROM dim_date WHERE is_holiday = TRUE ORDER BY full_date; returns 31 rows (10+ required), e.g. 20180101 Spring Festival (元旦), 20180215 Spring Festival, 20180405 Qingming, 20181001 National Day.",
      visible="The full-width table header and the 31 holiday rows (or at least the first 15 rows plus the '(31 rows)' count line).",
      section="Task 2, Section 2.3 (Date dimension)", caption="Output of SELECT * FROM dim_date WHERE is_holiday = TRUE (31 holiday rows)",
      verify="Row count line shows 31 rows; holiday_name column is not null for every row."),
 dict(id="S05", task="2.2", rubric="Handwritten grain worksheet photo",
      title="Handwritten grain worksheet (genuine group photo)", file="S05_task2_grain_worksheet.png",
      app="Physical paper + phone/camera", db="Not applicable",
      prep="Print docs/worksheets/S04_grain_worksheet_blank.pdf (A4 portrait). Read docs/MANUAL_EVIDENCE_GUIDE.md section 2 and the typed answers PDF. Write the four answers by hand on the printed sheet.",
      cmd="Write by hand: (1) grain sentence, (2) what is lost at a higher aggregation, (3) estimated row count 1,458,161, (4) non-additive fact unit_price. Photograph the complete sheet from above.",
      loc="Paper and camera/phone",
      expected="Clear photo of the printed worksheet with your own handwriting in all four fields, the group name G2 TT1L, your name and the real date.",
      visible="All four questions and handwritten answers, full page inside the frame.",
      section="Task 2, Section 2.2 (Handwritten worksheet)", caption="Handwritten grain worksheet completed by the group (grain answer, lost detail, row counts)",
      verify="Genuine handwriting; four fields answered; row count 1,458,161; genuine date."),
 dict(id="S06", task="2.3", rubric="Holiday vs weekday volume comparison",
      title="Holiday vs weekday vs weekend order volume", file="S06_task2_holiday_vs_weekday.png",
      app=PS, db="Reads logs/task2_date_dimension.out (produced by gsql)",
      prep="logs/task2_date_dimension.out exists after running the Task 2.3 check script.",
      cmd="Select-String -Path logs/task2_date_dimension.out -Pattern 'Public holiday','Ordinary weekday','Weekend' -Context 2,2",
      loc="Windows PowerShell",
      expected="Three rows: Public holiday (31 days) 3,422.3 lines/day, Ordinary weekday 4,003.6, Weekend 4,119.2, and the difference -14.5 % vs weekday.",
      visible="The three day-type rows with order lines per day and the holiday difference row.",
      section="Task 2, Section 2.3 (Holiday vs weekday)", caption="Holiday vs weekday vs weekend order volume comparison output",
      verify="Values match logs/task2_date_dimension.out: 3,422.3 / 4,003.6 / 4,119.2, -14.5 %."),
 dict(id="S07", task="2.5", rubric="Column-store DDL proof (\\d+)",
      title="Column-store table description", file="S07_task2_column_store_ddl.png",
      app=GQL, db=DB,
      prep="Tables exist in cit6234. Use a terminal at least 120 characters wide.",
      cmd="docker exec -it og7e bash -c 'su - omm -c \"gsql -d cit6234 -p 5432 -c \\\"\\d+ fact_order_line\\\"\"'",
      loc="Git Bash (docker exec og7e, gsql as omm)",
      expected="gsql \\d+ output for fact_order_line: column list (date_key, time_key, user_key, item_key, quantity, unit_price, gross_amount, year_month) plus the table footer showing storage type 'ORIENTATION=COLUMN' / 'COLUMN' and compression.",
      visible="The table name, the column list and the footer line that shows column-store orientation.",
      section="Task 2, Section 2.5 (Column-store DDL)", caption="openGauss \\d+ output showing column-store fact table",
      verify="The footer clearly shows column orientation; all 8 columns visible."),
 dict(id="S08", task="3.2", rubric="Raw data quality problem rows",
      title="Raw JD user_order rows with truncated timestamp", file="S08_task3_raw_problem.png",
      app="Git Bash", db="Reads raw file data/raw/JD_IJCAI 19/user_order (no database)",
      prep="Original raw files are in data/raw/JD_IJCAI 19/ (read-only).",
      cmd="head -n 4 \"data/raw/JD_IJCAI 19/user_order\" ; echo '--- raw rows with truncated time ---' ; grep -n '2018-06-17 15:25:' \"data/raw/JD_IJCAI 19/user_order\" | head -n 3",
      loc="Git Bash (or PowerShell: Get-Content -TotalCount 4)",
      expected="Raw pipe-separated rows: user_id|item_id|quantity|datetime|date, with rows showing the time '2018-06-17 15:25:' (missing seconds) and the date-only order_date.",
      visible="At least 3 raw data rows and one truncated timestamp row.",
      section="Task 3, Section 3.2 (Part 1 raw data)", caption="Raw JD user_order rows showing the truncated timestamp 2018-06-17 15:25:",
      verify="Raw rows are unedited; the truncated timestamp is visible."),
 dict(id="S09", task="3.2", rubric="Reject/fix error log and counts",
      title="Reject log, fix log and cleaning summary", file="S09_task3_reject_log.png",
      app="Git Bash", db="Reads data/rejected/*.csv and data/metadata/clean_summary.json",
      prep="Cleaning script already ran and produced these files.",
      cmd="head -n 6 data/rejected/reject_log.csv ; echo '--- fix log ---' ; head -n 4 data/rejected/fix_log.csv ; echo '--- summary ---' ; cat data/metadata/clean_summary.json",
      loc="Git Bash",
      expected="reject_log.csv rows (337 DUPLICATE_ORDER_ROW + 98 MALFORMED_QUOTE records = 435 rows), fix_log.csv rows with issue TRUNCATED_SECONDS_FIXED, and clean_summary.json totals: 12,005 fixed timestamps, 1,458,161 cleaned rows.",
      visible="Log column headers, a few sample rows of each log and the summary counts.",
      section="Task 3, Section 3.2 (Part 2 logs)", caption="Reject log and fix log with issue codes and raw values (reject_log.csv, fix_log.csv)",
      verify="Counts match: 435 rejected rows, 12,005 fixes, 1,458,161 clean rows."),
 dict(id="S10", task="3.2", rubric="Cleaned data rows",
      title="Cleaned staging rows after the fixes", file="S10_task3_cleaned_rows.png",
      app="Git Bash", db="Not applicable (reads data/cleaned/stg_order.csv)",
      prep="data/cleaned/stg_order.csv exists after cleaning.",
      cmd="head -n 6 data/cleaned/stg_order.csv ; grep -n '2018-06-17 15:25:00' data/cleaned/stg_order.csv | head -n 2",
      loc="Git Bash",
      expected="Cleaned order rows with columns user_id,item_id,quantity,order_datetime,order_date,order_hour,src_line, correct timestamps (e.g. 2018-06-17 15:25:00) and positive quantities.",
      visible="Header line and 4-6 cleaned rows, including one fixed timestamp row.",
      section="Task 3, Section 3.2 (Part 3 cleaned data)", caption="Cleaned staging rows (data/cleaned/stg_order.csv) after the fixes",
      verify="Header columns visible; truncated timestamp is now 2018-06-17 15:25:00."),
 dict(id="S11", task="3.3", rubric="ETL verification: counts, orphans, date range",
      title="ETL verification queries output", file="S11_task3_etl_verify.png",
      app=GQL, db=DB,
      prep="Warehouse loaded. logs/etl_verify.out exists.",
      cmd="bash scripts/etl/gsql_run.sh sql/etl/03_verify.sql logs/etl_verify.out ; cat logs/etl_verify.out",
      loc="Git Bash (gsql via docker exec og7e)",
      expected="Row-count reconciliation (staging 1,458,161 = fact 1,458,161), four orphan checks all 0 (orphan_dim_date, orphan_dim_time, orphan_dim_user, orphan_dim_item), date range 20180218 to 20190218, dimension counts and total gross amount 329,628,822.65.",
      visible="The verification query results with the count table, the four zero orphan rows and the date-range row.",
      section="Task 3, Section 3.3 (Verification queries)", caption="Verification outputs: row count reconciliation, orphan checks 0, date range 20180218-20190218",
      verify="All orphan results are 0; staging count equals fact count."),
 dict(id="S12", task="4.1", rubric="Stored procedure output",
      title="Stored procedure sp_monthly_category_report output", file="S12_task4_sp_output.png",
      app=GQL, db=DB,
      prep="Procedure sp_monthly_category_report and table report_monthly_category exist.",
      cmd="bash scripts/etl/gsql_run.sh sql/procedures/02_call_sp_monthly_category_report.sql logs/task4_1_call_sp.out ; cat logs/task4_1_call_sp.out",
      loc="Git Bash (gsql via docker exec og7e)",
      expected="CALL sp_monthly_category_report(201811, 1000000); followed by SELECT output with 5 rows: 家用电器 11,974,338.31; 电脑、办公 6,643,046.86; 手机通讯 4,208,295.32; 食品饮料 3,112,087.58; 母婴 2,551,569.02.",
      visible="The CALL line and the 5-row result table with headers.",
      section="Task 4, Section 4.1", caption="Stored procedure output: report_monthly_category rows for November 2018",
      verify="Five rows, top value 11,974,338.31, order sorted by revenue."),
 dict(id="S13", task="4.2", rubric="Trigger before/after demonstration",
      title="Trigger before, after and rollback", file="S13_task4_trigger.png",
      app=GQL, db=DB,
      prep="Trigger trg_flag_large_order, table order_audit_log and oltp_basket_line exist.",
      cmd="bash scripts/etl/gsql_run.sh sql/triggers/02_demo_trigger.sql logs/task4_2_demo_trigger.out ; cat logs/task4_2_demo_trigger.out",
      loc="Git Bash (gsql via docker exec og7e)",
      expected="Before: 0 audit rows for the test basket. After inserting 150 units: FLAGGED_FOR_REVIEW audit row. Inserting 600 units: ERROR 'Order line quantity 600 is above the 500 unit limit...'. After ROLLBACK: 0 rows for the test basket.",
      visible="The ERROR line and the three result rows (before 0, FLAGGED_FOR_REVIEW, rollback 0).",
      section="Task 4, Section 4.2", caption="Trigger demo: before (0 rows), after 150-unit insert (FLAGGED_FOR_REVIEW), 600-unit insert blocked, rollback 0",
      verify="Error message visible; audit row present; rollback leaves 0 rows."),
 dict(id="S14", task="4.3", rubric="User-defined function output",
      title="Function fn_item_performance output", file="S14_task4_function.png",
      app=GQL, db=DB,
      prep="Function fn_item_performance exists.",
      cmd="bash scripts/etl/gsql_run.sh sql/functions/02_run_fn_item_performance.sql logs/task4_3_run_fn.out ; cat logs/task4_3_run_fn.out",
      loc="Git Bash (gsql via docker exec og7e)",
      expected="8 rows: item_id, units_sold, order_lines, demand_label (Best seller / Steady seller / Slow mover). Example top row 2922989 | 2126 | 1172 | Best seller.",
      visible="The SELECT with fn_item_performance(...) and the rows with the demand_label column.",
      section="Task 4, Section 4.3", caption="User-defined function fn_item_performance output for the 8 best-selling items",
      verify="demand_label values are readable; 8 rows shown."),
 dict(id="S15", task="4.4", rubric="Complex query output",
      title="Complex query output (38 category rows, CASE segments)", file="S15_task4_complex_query.png",
      app=GQL, db=DB,
      prep="Warehouse tables loaded.",
      cmd="bash scripts/etl/gsql_run.sh sql/analytical_queries/02_complex_query.sql logs/task4_4_complex_query.out ; head -n 22 logs/task4_4_complex_query.out",
      loc="Git Bash (gsql via docker exec og7e)",
      expected="Q4 2018 category rows with columns category, order_lines, units, revenue_cny, buyers, avg_listed_price, action_segment. Example 家用电器 22,854 | 26,450 | 25,332,802.36 | 13,967 | 1,044.34 | Invest - expand range.",
      visible="Column headers and the top 5-8 rows with the action_segment values, and the '(38 rows)' count line if possible.",
      section="Task 4, Section 4.4", caption="Complex query output: 38 category rows with CASE action segments",
      verify="Top row 家用电器 25,332,802.36 Invest - expand range; 38 rows total in log."),
 dict(id="S16", task="4.5", rubric="Advanced grouping output",
      title="ROLLUP output with COALESCE subtotal labels", file="S16_task4_rollup.png",
      app=GQL, db=DB,
      prep="Warehouse tables loaded.",
      cmd="bash scripts/etl/gsql_run.sh sql/analytical_queries/03_advanced_grouping.sql logs/task4_5_grouping.out ; head -n 30 logs/task4_5_grouping.out",
      loc="Git Bash (gsql via docker exec og7e)",
      expected="Rows grouped by category with ROLLUP over price_band, labels 'All categories' and 'All price bands' instead of NULL, and the '(85 rows)' count at the end of the result.",
      visible="The labels 'All categories' / 'All price bands' in the first columns and a few subtotal rows.",
      section="Task 4, Section 4.5", caption="ROLLUP output: category x price-band rows with COALESCE subtotal labels",
      verify="No raw NULL in label columns; subtotal labels present."),
 dict(id="S17", task="4.6", rubric="View output and comment",
      title="View vw_monthly_category_revenue output and comment", file="S17_task4_view.png",
      app=GQL, db=DB,
      prep="View vw_monthly_category_revenue created with COMMENT ON VIEW.",
      cmd="bash scripts/etl/gsql_run.sh sql/analytical_queries/06_use_view.sql logs/task4_6_use_view.out ; cat logs/task4_6_use_view.out",
      loc="Git Bash (gsql via docker exec og7e)",
      expected="Query on pg_description showing the view comment (business question), then SELECT * FROM vw_monthly_category_revenue WHERE year_month = 201811 LIMIT 5 with November top-5 categories (家用电器 11,974,338.31 ...).",
      visible="The comment text and the 5-row result table.",
      section="Task 4, Section 4.6", caption="View output and the COMMENT ON VIEW text from pg_description",
      verify="Comment readable; five rows returned."),
 dict(id="S18", task="4.7", rubric="Window function output",
      title="LAG / RANK window function output", file="S18_task4_window.png",
      app=GQL, db=DB,
      prep="Warehouse tables loaded.",
      cmd="bash scripts/etl/gsql_run.sh sql/analytical_queries/05_window_function_growth.sql logs/task4_7_window.out ; head -n 28 logs/task4_7_window.out",
      loc="Git Bash (gsql via docker exec og7e)",
      expected="Top-5 categories per month with previous-month revenue, growth % and rank (65 rows). Example November 2018 食品饮料 growth +77.4 %, rank 4.",
      visible="Header row with prev_revenue, growth %, revenue_rank and rows showing growth values.",
      section="Task 4, Section 4.7", caption="Window function output: LAG previous-month revenue, growth % and RANK per month",
      verify="Growth values and ranks visible; 65 rows in the log."),
 dict(id="S19", task="4.8", rubric="EXPLAIN ANALYZE on row-store",
      title="EXPLAIN ANALYZE output, row-store table", file="S19_task4_explain_row.png",
      app="Git Bash (reads saved log)", db=DB,
      prep="Benchmark logs exist: logs/bench_row_run1.out (produced by scripts/etl/04_bench_storage.py).",
      cmd="Get-Content logs/bench_row_run1.out",
      loc="Windows PowerShell (or cat in Git Bash)",
      expected="Three EXPLAIN (ANALYZE, TIMING ON) plans for Q1, Q2, Q3 on fact_order_line_row, each ending with 'Total runtime: ... ms' (Q1 about 398 ms, Q2 about 123 ms, Q3 about 755 ms).",
      visible="The query label (Q1/Q2/Q3), plan lines and the Total runtime line.",
      section="Task 4, Section 4.8 (EXPLAIN ANALYZE evidence)", caption="EXPLAIN ANALYZE output on the row-store table (Q1-Q3)",
      verify="Total runtime lines visible for all three queries."),
 dict(id="S20", task="4.8", rubric="EXPLAIN ANALYZE on column-store",
      title="EXPLAIN ANALYZE output, column-store table", file="S20_task4_explain_column.png",
      app="Git Bash (reads saved log)", db=DB,
      prep="logs/bench_column_run1.out exists.",
      cmd="Get-Content logs/bench_column_run1.out",
      loc="Windows PowerShell (or cat in Git Bash)",
      expected="Plans for Q1, Q2, Q3 on fact_order_line_col with Total runtime lines (about 40 ms, 27 ms, 61 ms).",
      visible="Query labels, plan lines, Total runtime values.",
      section="Task 4, Section 4.8 (EXPLAIN ANALYZE evidence)", caption="EXPLAIN ANALYZE output on the column-store table (Q1-Q3)",
      verify="Three Total runtime lines visible; values much lower than row-store."),
 dict(id="S21", task="4.8", rubric="EXPLAIN ANALYZE on MOT table",
      title="EXPLAIN ANALYZE output, MOT table", file="S21_task4_explain_mot.png",
      app="Git Bash (reads saved log)", db=DB,
      prep="logs/bench_mot_run1.out exists.",
      cmd="Get-Content logs/bench_mot_run1.out",
      loc="Windows PowerShell (or cat in Git Bash)",
      expected="Plans for Q1, Q2, Q3 on fact_order_line_mot with Total runtime lines (about 433 ms, 178 ms, 810 ms).",
      visible="Query labels, plan lines, Total runtime values.",
      section="Task 4, Section 4.8 (EXPLAIN ANALYZE evidence)", caption="EXPLAIN ANALYZE output on the MOT table (Q1-Q3)",
      verify="Three Total runtime lines visible."),
 dict(id="S22", task="4.8", rubric="Storage benchmark timing table",
      title="Timing table saved by the benchmark script", file="S22_task4_storage_table.png",
      app=PS, db="Not applicable (reads CSV)",
      prep="evidence/benchmarks/task4_8_storage_times.csv exists.",
      cmd="Import-Csv evidence/benchmarks/task4_8_storage_times.csv | Format-Table -AutoSize",
      loc="Windows PowerShell",
      expected="Rows per query (Q1, Q2, Q3) x engine (row, column, mot) with run, total_runtime_ms; medians 398.26/40.33/433.23 (Q1), 123.29/27.46/177.92 (Q2), 754.56/60.61/810.32 (Q3).",
      visible="The table with query, engine and total_runtime_ms columns.",
      section="Task 4, Section 4.8 (Measured execution time)", caption="Timing table saved by the benchmark script (task4_8_storage_times.csv)",
      verify="CSV name and values readable."),
 dict(id="S23", task="5", rubric="Optimisation baseline EXPLAIN ANALYZE",
      title="EXPLAIN ANALYZE: baseline query", file="S23_task5_explain_baseline.png",
      app="Git Bash (reads saved log)", db=DB,
      prep="logs/opt_baseline_run1.out exists.",
      cmd="Get-Content logs/opt_baseline_run1.out",
      loc="Windows PowerShell / Git Bash",
      expected="EXPLAIN ANALYZE of the Task 4.4 target query on fact_order_line (baseline, no index, no partition) with Total runtime near 2,855 ms.",
      visible="The plan and the Total runtime line.",
      section="Task 5, Section 5 (Measured results)", caption="EXPLAIN ANALYZE: baseline query on fact_order_line",
      verify="Total runtime visible and comparable to baseline median 2,854.93 ms."),
 dict(id="S24", task="5", rubric="Optimisation: indexes only EXPLAIN ANALYZE",
      title="EXPLAIN ANALYZE: indexes only", file="S24_task5_explain_indexes.png",
      app="Git Bash (reads saved log)", db=DB,
      prep="logs/opt_indexes_only_run1.out exists.",
      cmd="Get-Content logs/opt_indexes_only_run1.out",
      loc="Windows PowerShell / Git Bash",
      expected="Plan showing index scans (idx_fact_order_line_month etc.) and Total runtime near 2,948 ms.",
      visible="Index names in the plan and Total runtime line.",
      section="Task 5, Section 5 (Measured results)", caption="EXPLAIN ANALYZE: indexes only",
      verify="Index scan lines visible."),
 dict(id="S25", task="5", rubric="Optimisation: partitions only EXPLAIN ANALYZE",
      title="EXPLAIN ANALYZE: partitions only", file="S25_task5_explain_partitions.png",
      app="Git Bash (reads saved log)", db=DB,
      prep="logs/opt_partitions_only_run1.out exists.",
      cmd="Get-Content logs/opt_partitions_only_run1.out",
      loc="Windows PowerShell / Git Bash",
      expected="Plan on fact_order_line_part with partition pruning lines (Iterations, Selected Partitions 9..11) and Total runtime near 3,157 ms.",
      visible="Partition scan lines and Total runtime line.",
      section="Task 5, Section 5 (Measured results)", caption="EXPLAIN ANALYZE: partitions only",
      verify="Partition pruning lines visible."),
 dict(id="S26", task="5", rubric="Optimisation: both EXPLAIN ANALYZE",
      title="EXPLAIN ANALYZE: partitions + local indexes", file="S26_task5_explain_both.png",
      app="Git Bash (reads saved log)", db=DB,
      prep="logs/opt_both_run1.out exists.",
      cmd="Get-Content logs/opt_both_run1.out",
      loc="Windows PowerShell / Git Bash",
      expected="Plan showing partition pruning and local index scans, Total runtime near 2,896 ms.",
      visible="Partition lines, index names and Total runtime line.",
      section="Task 5, Section 5 (Measured results)", caption="EXPLAIN ANALYZE: partitions + local indexes",
      verify="Both partition lines and local index names visible."),
 dict(id="S27", task="5", rubric="Optimisation timing table",
      title="Optimisation timing table and query_dop supplement", file="S27_task5_timing_table.png",
      app=PS, db="Not applicable (reads CSV)",
      prep="evidence/benchmarks/task5_optimisation_times.csv and task5_dop_supplement.csv exist.",
      cmd="Import-Csv evidence/benchmarks/task5_optimisation_times.csv | Format-Table -AutoSize ; Import-Csv evidence/benchmarks/task5_dop_supplement.csv | Format-Table -AutoSize",
      loc="Windows PowerShell",
      expected="Stage rows baseline/indexes_only/partitions_only/both with total_runtime_ms; supplement rows indexed 404.27 ms and partitioned+indexed 287.08 ms with query_dop = 4.",
      visible="Both tables with stage/config and runtime columns.",
      section="Task 5, Section 5 (Measured results / query_dop)", caption="Task 5 timing table and query_dop supplement",
      verify="Stage names and runtimes readable."),
 dict(id="S28", task="6.2", rubric="Vector table row count and index list",
      title="rag_documents count and index definitions", file="S28_task6_rag_indexes.png",
      app=GQL, db=DB,
      prep="Task 6 tables and indexes exist (sql/vector_rag).",
      cmd="docker exec og7e bash -c 'su - omm -c \"gsql -d cit6234 -p 5432 -c \\\"SELECT COUNT(*) FROM rag_documents;\\\" -c \\\"SELECT indexname, indexdef FROM pg_indexes WHERE tablename = '\''rag_documents'\'';\\\"\"'",
      loc="Git Bash (docker exec og7e)",
      expected="COUNT(*) = 17,628 and two indexes: idx_rag_embedding_hnsw USING hnsw (embedding vector_l2_ops) WITH (m=16, ef_construction=64) and idx_rag_bm25 USING bm25 (content).",
      visible="Count 17628 and both index definitions (vector_l2_ops and bm25).",
      section="Task 6, Section 6.2 (Vector setup)", caption="Vector table row count (17,628) and index list: HNSW (vector_l2_ops) and BM25",
      verify="17,628 rows; both index definitions readable."),
 dict(id="S29", task="6.3", rubric="RAG answers with and without retrieval",
      title="RAG demo answers with and without retrieval", file="S29_task6_rag_examples.png",
      app="Git Bash (reads evidence/rag/rag_examples.md)", db="Not applicable (saved evaluation output)",
      prep="evidence/rag/rag_examples.md exists from scripts/rag/04_rag_demo.py. Ollama is not needed to view the saved file.",
      cmd="Get-Content evidence/rag/rag_examples.md -TotalCount 60",
      loc="Windows PowerShell / Git Bash (or open the file in Notepad)",
      expected="Three questions with the gold answer, top retrieved chunk and two answers: same LLM without retrieval (wrong on Supreme Court size and Halley's Comet 2039) and with RAG (refuses when context lacks the answer; correct mid-2061 for Halley's Comet).",
      visible="At least one full question block showing both answers side by side (without retrieval vs with RAG).",
      section="Task 6, Section 6.3", caption="RAG answers with and without retrieval (evidence/rag/rag_examples.md)",
      verify="Both answer columns visible for at least one question."),
 dict(id="S30", task="6.4", rubric="Recall@5, MRR, NDCG@10 for vector and BM25",
      title="Retrieval evaluation metrics output", file="S30_task6_eval_metrics.png",
      app="Git Bash (reads evidence/rag/eval_metrics.json)", db="Not applicable (saved evaluation output)",
      prep="evidence/rag/eval_metrics.json exists from scripts/rag/03_evaluate.py; logs/task6_eval.log has the printed metrics.",
      cmd="Get-Content evidence/rag/eval_metrics.json",
      loc="Windows PowerShell (or cat in Git Bash / open in Notepad)",
      expected="JSON with questions_evaluated 100, vector: recall5 0.95, mrr 0.8903, ndcg10 0.6658, mean_query_ms 3.51; bm25: 0.93, 0.8004, 0.5544, mean_query_ms 1.64.",
      visible="The vector and bm25 metric blocks with all three values.",
      section="Task 6, Section 6.4", caption="Evaluation output: Recall@5, MRR and NDCG@10 for vector search and BM25",
      verify="Values match the report table."),
 dict(id="S31", task="7.2", rubric="Signed contribution statement",
      title="Signed contribution statement (all four members)", file="S31_appendix_a_signed_statement.jpg",
      app="Physical paper + pen + camera/scanner", db="Not applicable",
      prep="Print the Appendix A table from the report (page with 'Signed Contribution Statement'). Each member signs with their own signature and writes the date by hand.",
      cmd="All four members sign and date the printed statement. Photograph or scan the signed page (JPG or PNG, clear and straight).",
      loc="Paper, pen, camera/scanner",
      expected="Signed statement table with four names, four IDs, four handwritten signatures and dates.",
      visible="All four rows with signatures and dates; text readable.",
      section="Appendices, Appendix A", caption="Signed contribution statement from all four members (photo/scan)",
      verify="Every member signed and dated; the four names/IDs match the cover."),
]

CSV_COLS = ["Screenshot ID", "Task", "Rubric requirement", "Filename", "Application", "Database",
            "Exact command", "Required visible output", "Report section", "Figure caption",
            "Capture timestamp", "Status", "Verification result"]


def write_csv():
    out = ROOT / "evidence" / "evidence_register.csv"
    for target in (out, ROOT / "evidence" / "evidence_register_v2.csv"):
        try:
            with open(target, "w", newline="", encoding="utf-8-sig") as f:
                w = csv.writer(f)
                w.writerow(CSV_COLS)
                for s in SHOTS:
                    w.writerow([s["id"], s["task"], s["rubric"], s["file"], s["app"], s["db"], s["cmd"],
                                s["visible"], s["section"], s["caption"], "", "Pending (manual capture)",
                                "Pending"])
            print("wrote", target)
            if target != out:
                print("NOTE: evidence_register.csv is open in another program; close it, then rename "
                      "evidence_register_v2.csv to evidence_register.csv (or rerun this script).")
            return
        except PermissionError:
            print("locked:", target)


def write_guide():
    L = []
    L.append("# Screenshot Capture Guide - CIT6234 Assignment 1 (G2 TT1L)\n")
    L.append("Every screenshot needed by the report, in report order: S01-S31. "
             "The report has a visible 'SCREENSHOT STILL NEEDED' box for each one. "
             "When you save a file with the exact filename into `evidence/selected/` and rebuild, "
             "the box is replaced by the screenshot automatically.\n")
    L.append("## Before you start\n")
    L.append("1. Start the database container: open **Docker Desktop** (or run `docker start og7e`). "
             "Check it is up: `docker ps` shows `og7e` with status `Up`.")
    L.append("2. Open **Git Bash** in the project folder (right-click the project folder, "
             "'Open Git Bash here'). The project folder is `C:\\Users\\hadia\\Desktop\\CLASSWORK\\2630  "
             "(Current Classwork)\\Advanced Database\\Assignment 1`.")
    L.append("3. Check a command works once: `bash scripts/etl/gsql_run.sh sql/etl/03_verify.sql logs/etl_verify.out` "
             "should finish without an error.")
    L.append("4. Keep the window at least 120 characters wide (maximise PowerShell) so tables are not wrapped.")
    L.append("5. Save each screenshot as PNG into `evidence/selected/` with the exact filename. "
             "Keep the original if you edit it; do not alter the output itself.")
    L.append("6. Passwords: never include a password in a screenshot. The gsql commands use the local "
             "`omm` socket, so no password is shown.\n")
    L.append("## Capture method (Windows)\n")
    L.append("1. Open the application named in the item (PowerShell, Git Bash, Docker gsql, browser, or camera).")
    L.append("2. Run the exact command shown (copy-paste it).")
    L.append("3. Wait until the output is complete; scroll so the command line and the result are both visible.")
    L.append("4. Press **Win + Shift + S**, drag a rectangle around the terminal area with the command and result.")
    L.append("5. Open **Paint**, press **Ctrl + V**, then **File > Save as > PNG** with the exact filename below.")
    L.append("6. Put the file in `evidence/selected/` (and keep a copy in `evidence/raw/`).")
    L.append("7. Rebuild the report and check the figure: see `docs/FINAL_SUBMISSION_CHECKLIST.md` step 4.\n")
    L.append("## Which screenshots cannot be automated\n")
    L.append("`S02` (hand-drawn ERD photo), `S05` (handwritten grain worksheet photo) and `S31` (signed statement) "
             "must be made by the group on paper. The rest are computer screenshots that you capture with the "
             "steps above. (An automatic capture attempt from a script was not possible in this session because the "
             "scripted shell has no visible desktop window.)\n")
    L.append("---\n")
    for s in SHOTS:
        L.append(f"## {s['id']} - {s['title']}\n")
        L.append(f"**Filename:** `{s['file']}`  |  **Save in:** `evidence/selected/`\n")
        L.append(f"- **Purpose:** proves {s['rubric']} (Task {s['task']}).")
        L.append(f"- **Application:** {s['app']}.")
        L.append(f"- **Database:** {s['db']}.")
        L.append(f"- **Preparation:** {s['prep']}")
        L.append("- **Exact command or SQL (copy-paste):**\n")
        L.append("```bash")
        L.append(s["cmd"])
        L.append("```\n")
        L.append(f"- **Execution location:** {s['loc']}.")
        L.append(f"- **Expected result (example):** {s['expected']}")
        L.append(f"- **Capture instructions:** {CAPTURE} {s['visible']}")
        L.append(f"- **Report placement:** {s['section']}.")
        L.append(f"- **Figure caption:** Figure N: {s['caption']} (the number is added automatically by the builder).")
        L.append(f"- **Verification before you tick it done:** {s['verify']}\n")
    L.append("---\n")
    L.append("## After the screenshots are saved\n")
    L.append("```bash")
    L.append("python -W ignore scripts/report/02_build_report.py")
    L.append('# copy report/final/G2_TT1L_Assignment 1_final.docx to "$LOCALAPPDATA/Temp/fcopy_final.docx"')
    L.append('powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/report/02b_update_toc.ps1 -doc "$LOCALAPPDATA/Temp/fcopy_final.docx" -out "$LOCALAPPDATA/Temp/fcopy_final_out.docx"')
    L.append('powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/report/export_pdf.ps1 -doc "$LOCALAPPDATA/Temp/fcopy_final_out.docx" -pdf "$LOCALAPPDATA/Temp/fcopy_plain.pdf"')
    L.append("```")
    L.append("Open the PDF and confirm that the placeholder box is gone and the screenshot is readable.\n")
    out = ROOT / "docs" / "SCREENSHOT_CAPTURE_GUIDE.md"
    out.write_text("\n".join(L), encoding="utf-8")
    print("wrote", out)


if __name__ == "__main__":
    write_csv()
    write_guide()
