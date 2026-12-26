# Picture commands

Every command was tested. Save each picture in `screenshots/` under the name shown. No passwords in any picture.

**gsql pictures.** Log in from PowerShell:

```powershell
docker exec -it og7e su - omm -c "gsql -d cit6234 -r -v PROMPT1='%/%R%# '"
```

For timings (01 to 10): run the commands twice, type `\! clear`, run them a third time, and capture that run. The first run after a break is slow, because the data is not in memory yet. Do not use the AI model in the five minutes before.

**DBeaver pictures.** SQL editor on top, result below, and the status line under the grid, which shows the row count and the time.

## Batch 1: Task 4.8 (gsql)

### `02_t48_q2.png`

```sql
EXPLAIN (ANALYZE, COSTS OFF)
SELECT user_key, item_key, gross_amount FROM fact_order_line_row
WHERE year_month = 201811 AND gross_amount >= 5000;

EXPLAIN (ANALYZE, COSTS OFF)
SELECT user_key, item_key, gross_amount FROM fact_order_line_col
WHERE year_month = 201811 AND gross_amount >= 5000;

EXPLAIN (ANALYZE, COSTS OFF)
SELECT user_key, item_key, gross_amount FROM fact_order_line_mot
WHERE year_month = 201811 AND gross_amount >= 5000;
```

You should see: Three plans, 1,305 rows each. About 120, 27 and 165 ms.

### `03_t48_q3.png`

```sql
EXPLAIN (ANALYZE, COSTS OFF)
SELECT COUNT(*), SUM(quantity), AVG(quantity), MAX(unit_price),
       SUM(gross_amount), AVG(gross_amount) FROM fact_order_line_row;

EXPLAIN (ANALYZE, COSTS OFF)
SELECT COUNT(*), SUM(quantity), AVG(quantity), MAX(unit_price),
       SUM(gross_amount), AVG(gross_amount) FROM fact_order_line_col;

EXPLAIN (ANALYZE, COSTS OFF)
SELECT COUNT(*), SUM(quantity), AVG(quantity), MAX(unit_price),
       SUM(gross_amount), AVG(gross_amount) FROM fact_order_line_mot;
```

You should see: Three plans. About 490, 48 and 540 ms.

### `04_t48_q4.png`

```sql
EXPLAIN (ANALYZE, COSTS OFF)
SELECT * FROM fact_order_line_row WHERE order_line_no = 700000;

EXPLAIN (ANALYZE, COSTS OFF)
SELECT * FROM fact_order_line_col WHERE order_line_no = 700000;

EXPLAIN (ANALYZE, COSTS OFF)
SELECT * FROM fact_order_line_mot WHERE order_line_no = 700000;
```

You should see: Three plans with an index scan. Row and MOT far below 1 ms, column about 1 ms.

### `05_t48_tables.png`

```sql
\d+ fact_order_line_col
\d+ fact_order_line_mot
```

You should see: `orientation=column` in the first, `Server: mot_server` in the second.

## Batch 2: Task 5 (gsql, window full screen, zoom out with Ctrl and minus)

### `06_t5_before.png`

```sql
SET search_path = t5_plain, public;

EXPLAIN (ANALYZE, COSTS OFF)
SELECT c.cid1_name_en                 AS category,
       COUNT(*)                       AS order_lines,
       ROUND(SUM(f.gross_amount), 0)  AS revenue_yuan,
       COUNT(DISTINCT f.user_key)     AS buyers,
       ROUND(AVG(i.listed_price), 0)  AS avg_price,
       CASE WHEN SUM(f.gross_amount) >= 5000000 AND AVG(i.listed_price) >= 150 THEN 'Invest'
            WHEN SUM(f.gross_amount) >= 1500000 THEN 'Monitor'
            ELSE 'Urgent Review'
       END                            AS action
FROM fact_order_line f
JOIN dim_date     d ON d.date_key     = f.date_key
JOIN dim_item     i ON i.item_key     = f.item_key
JOIN dim_category c ON c.category_key = i.category_key
WHERE d.year = 2018 AND d.quarter = 4
  AND f.year_month BETWEEN 201810 AND 201812
  AND i.listed_price IS NOT NULL
GROUP BY c.cid1_name_en
ORDER BY revenue_yuan DESC;
```

You should see: `CStore Scan on fact_order_line`, about 1,390 ms.

### `07_t5_indexes.png`

```sql
SET search_path = t5_index, public;

EXPLAIN (ANALYZE, COSTS OFF)
SELECT c.cid1_name_en                 AS category,
       COUNT(*)                       AS order_lines,
       ROUND(SUM(f.gross_amount), 0)  AS revenue_yuan,
       COUNT(DISTINCT f.user_key)     AS buyers,
       ROUND(AVG(i.listed_price), 0)  AS avg_price,
       CASE WHEN SUM(f.gross_amount) >= 5000000 AND AVG(i.listed_price) >= 150 THEN 'Invest'
            WHEN SUM(f.gross_amount) >= 1500000 THEN 'Monitor'
            ELSE 'Urgent Review'
       END                            AS action
FROM fact_order_line f
JOIN dim_date     d ON d.date_key     = f.date_key
JOIN dim_item     i ON i.item_key     = f.item_key
JOIN dim_category c ON c.category_key = i.category_key
WHERE d.year = 2018 AND d.quarter = 4
  AND f.year_month BETWEEN 201810 AND 201812
  AND i.listed_price IS NOT NULL
GROUP BY c.cid1_name_en
ORDER BY revenue_yuan DESC;
```

You should see: The same plan, no index scan, about 1,270 ms.

### `08_t5_partitions.png`

```sql
SET search_path = t5_part, public;

EXPLAIN (ANALYZE, COSTS OFF)
SELECT c.cid1_name_en                 AS category,
       COUNT(*)                       AS order_lines,
       ROUND(SUM(f.gross_amount), 0)  AS revenue_yuan,
       COUNT(DISTINCT f.user_key)     AS buyers,
       ROUND(AVG(i.listed_price), 0)  AS avg_price,
       CASE WHEN SUM(f.gross_amount) >= 5000000 AND AVG(i.listed_price) >= 150 THEN 'Invest'
            WHEN SUM(f.gross_amount) >= 1500000 THEN 'Monitor'
            ELSE 'Urgent Review'
       END                            AS action
FROM fact_order_line f
JOIN dim_date     d ON d.date_key     = f.date_key
JOIN dim_item     i ON i.item_key     = f.item_key
JOIN dim_category c ON c.category_key = i.category_key
WHERE d.year = 2018 AND d.quarter = 4
  AND f.year_month BETWEEN 201810 AND 201812
  AND i.listed_price IS NOT NULL
GROUP BY c.cid1_name_en
ORDER BY revenue_yuan DESC;
```

You should see: `Selected Partitions: 9..11`, about 1,230 ms.

### `09_t5_both.png`

```sql
SET search_path = t5_both, public;

EXPLAIN (ANALYZE, COSTS OFF)
SELECT c.cid1_name_en                 AS category,
       COUNT(*)                       AS order_lines,
       ROUND(SUM(f.gross_amount), 0)  AS revenue_yuan,
       COUNT(DISTINCT f.user_key)     AS buyers,
       ROUND(AVG(i.listed_price), 0)  AS avg_price,
       CASE WHEN SUM(f.gross_amount) >= 5000000 AND AVG(i.listed_price) >= 150 THEN 'Invest'
            WHEN SUM(f.gross_amount) >= 1500000 THEN 'Monitor'
            ELSE 'Urgent Review'
       END                            AS action
FROM fact_order_line f
JOIN dim_date     d ON d.date_key     = f.date_key
JOIN dim_item     i ON i.item_key     = f.item_key
JOIN dim_category c ON c.category_key = i.category_key
WHERE d.year = 2018 AND d.quarter = 4
  AND f.year_month BETWEEN 201810 AND 201812
  AND i.listed_price IS NOT NULL
GROUP BY c.cid1_name_en
ORDER BY revenue_yuan DESC;
```

You should see: `Selected Partitions: 9..11`, about 1,300 ms.

### `10_t5_rewritten.png`

```sql
SET search_path = t5_part, public;

EXPLAIN (ANALYZE, COSTS OFF)
SELECT category,
       SUM(order_lines)                              AS order_lines,
       ROUND(SUM(revenue), 0)                        AS revenue_yuan,
       COUNT(*)                                      AS buyers,
       ROUND(SUM(price_total) / SUM(order_lines), 0) AS avg_price,
       CASE WHEN SUM(revenue) >= 5000000
             AND SUM(price_total) / SUM(order_lines) >= 150 THEN 'Invest'
            WHEN SUM(revenue) >= 1500000 THEN 'Monitor'
            ELSE 'Urgent Review'
       END                                           AS action
FROM (
    SELECT c.cid1_name_en AS category, f.user_key,
           COUNT(*) AS order_lines, SUM(f.gross_amount) AS revenue, SUM(i.listed_price) AS price_total
    FROM fact_order_line f
    JOIN dim_date     d ON d.date_key     = f.date_key
    JOIN dim_item     i ON i.item_key     = f.item_key
    JOIN dim_category c ON c.category_key = i.category_key
    WHERE d.year = 2018 AND d.quarter = 4
      AND f.year_month BETWEEN 201810 AND 201812
      AND i.listed_price IS NOT NULL
    GROUP BY c.cid1_name_en, f.user_key
) per_buyer
GROUP BY category
ORDER BY revenue_yuan DESC;
```

You should see: No large sort, about 200 ms.

### `11_t5_tables.png`

```sql
\d t5_index.fact_order_line
\d t5_both.fact_order_line
```

You should see: Three psort indexes in both, and 13 partitions in the second.

**When batch 2 is finished, run `SET search_path = public;`** (or log in again). Otherwise the later pictures show the Task 5 copy of the fact table.

## Batch 3: date dimension (DBeaver)

### `12_date_holidays.png`

```sql
SELECT * FROM dim_date WHERE is_holiday = TRUE ORDER BY full_date;
```

You should see: 33 rows. Make the result panel tall enough for all of them.

### `13_date_quarters.png`

```sql
SELECT 'Q' || quarter AS quarter, COUNT(*) AS holidays
FROM dim_date
WHERE is_holiday = TRUE
GROUP BY quarter
ORDER BY quarter;
```

You should see: 12, 9, 3, 9.

### `14_date_volume.png`

```sql
SELECT CASE WHEN d.is_holiday THEN 'Holiday'
            WHEN d.is_weekend THEN 'Weekend'
            ELSE 'Weekday' END             AS day_type,
       COUNT(DISTINCT d.date_key)          AS days,
       COUNT(*)                            AS order_lines,
       ROUND(COUNT(*) * 1.0 / COUNT(DISTINCT d.date_key), 1) AS lines_per_day
FROM fact_order_line f
JOIN dim_date d ON d.date_key = f.date_key
GROUP BY 1
ORDER BY lines_per_day DESC;
```

You should see: Weekend 4,116.0, Weekday 4,003.2, Holiday 3,473.1.

## Batch 4: Task 6 (15, 16 and 22 in gsql, the others in PowerShell in the project folder)

### `15_rag_table.png`

```sql
\d+ rag_documents
SELECT COUNT(*) AS passages, COUNT(DISTINCT title) AS articles FROM rag_documents;
```

You should see: `vector(384)`, an hnsw and a bm25 index, 17,628 passages, 645 articles.

### `16_rag_search.png`

```sql
SELECT title, chunk_no,
       round((embedding <-> (SELECT embedding FROM rag_documents WHERE chunk_id = 201))::numeric, 3) AS distance
FROM rag_documents
ORDER BY embedding <-> (SELECT embedding FROM rag_documents WHERE chunk_id = 201)
LIMIT 5;

EXPLAIN (ANALYZE, COSTS OFF)
SELECT title FROM rag_documents
ORDER BY embedding <-> (SELECT embedding FROM rag_documents WHERE chunk_id = 201)
LIMIT 5;
```

You should see: Five Halley's Comet passages, and `Ann Index Scan using idx_rag_embedding_hnsw`.

### `17_rag_answer1.png`

```powershell
python scripts/rag/03_ask.py "when is halley's comet coming around again"
```

You should see: With retrieval: 2061.

### `18_rag_answer2.png`

```powershell
python scripts/rag/03_ask.py "who has the most money in the world in 2018"
```

You should see: Jeff Bezos or Bill Gates. Keep the first answer you get, even if it is wrong. The report explains it.

### `19_rag_answer3.png`

```powershell
python scripts/rag/03_ask.py "what is the mlb single season homerun record"
```

You should see: Both answers are probably wrong. The report explains why. Keep the first one.

### `20_rag_scores.png`

```powershell
python scripts/rag/04_evaluate.py
```

You should see: Vector 0.95, 0.89, 0.67. BM25 0.93, 0.80, 0.55.

### `21_rag_failure.png`

```powershell
python scripts/rag/03_ask.py "where was the last world cup tournament held"
```

You should see: Three single tournaments, not FIFA World Cup hosts.

### `22_rag_bm25.png`

```sql
SELECT /*+ indexscan(rag_documents idx_rag_bm25) */ title, chunk_no
FROM rag_documents
ORDER BY content <&> 'where was the last world cup tournament held' DESC
LIMIT 5;
```

You should see: FIFA World Cup hosts in second place.

## Batch 5: DDL and Task 3 (23 and 27 in gsql, 24 to 26 in DBeaver)

### `23_ddl_fact.png`

```sql
\d+ fact_order_line
```

You should see: `orientation=column` in the last line.

### `24_dq_raw.png`

```sql
SELECT source_line, user_id, item_id, quantity, order_time, is_simulated
FROM stg_order_raw
WHERE source_line IN (2, 55, 56, 9000001, 9000002, 9000003, 9000004, 9000005)
ORDER BY source_line;
```

You should see: 8 rows, five of them simulated.

### `25_dq_clean.png`

```sql
SELECT * FROM stg_order
WHERE order_line_no IN (2, 55, 56, 9000001, 9000002, 9000003, 9000004, 9000005)
ORDER BY order_line_no;
```

You should see: 3 rows. Lines 55 and 56 end in :00.

### `26_dq_log.png`

```sql
SELECT source_line, record_key, issue_code, action, raw_value
FROM etl_reject_log WHERE source_line > 9000000
UNION ALL
SELECT source_line, record_key, issue_code, action, raw_value
FROM etl_fix_log WHERE source_file = 'user_order' AND source_line IN (55, 56)
ORDER BY source_line;
```

You should see: 7 rows: two repaired, five rejected.

### `27_verify.png`

```sql

SELECT 'Source (raw)' AS source, COUNT(*) AS row_count FROM stg_order_raw
UNION ALL
SELECT 'Rejected and logged', COUNT(*) FROM etl_reject_log WHERE source_file = 'user_order'
UNION ALL
SELECT 'Fact table', COUNT(*) FROM fact_order_line;

SELECT 'dim_date' AS dimension, COUNT(*) AS orphans
FROM fact_order_line f LEFT JOIN dim_date d ON f.date_key = d.date_key WHERE d.date_key IS NULL
UNION ALL
SELECT 'dim_time', COUNT(*)
FROM fact_order_line f LEFT JOIN dim_time t ON f.time_key = t.time_key WHERE t.time_key IS NULL
UNION ALL
SELECT 'dim_user', COUNT(*)
FROM fact_order_line f LEFT JOIN dim_user u ON f.user_key = u.user_key WHERE u.user_key IS NULL
UNION ALL
SELECT 'dim_item', COUNT(*)
FROM fact_order_line f LEFT JOIN dim_item i ON f.item_key = i.item_key WHERE i.item_key IS NULL;

SELECT MIN(date_key), MAX(date_key) FROM fact_order_line;
```

You should see: 1,458,503, 342 and 1,458,161. Four zeros. 20180218 and 20190218.

## Batch 6: Task 4.1 to 4.7 (DBeaver)

### `28_t41_procedure.png`

```sql
CALL sp_monthly_category_report(201811, 1000000);

SELECT * FROM report_monthly_category
WHERE year_month = 201811
ORDER BY revenue_rank
LIMIT 5;
```

You should see: Run the CALL first, then the SELECT. 5 rows, Home Appliances first.

### `29_t42_before.png`

```sql
BEGIN;
SELECT * FROM order_audit_log;
```

You should see: Run one line at a time (Ctrl+Enter). The table is empty.

### `30_t42_after.png`

```sql
INSERT INTO oltp_basket VALUES (0, '2019-02-18 23:59:59');
INSERT INTO oltp_basket_line VALUES (0, '2019-02-18 23:59:59', 4803330, 150);
SELECT * FROM order_audit_log;
```

You should see: One row, 150 units, FLAGGED_FOR_REVIEW.

### `31_t42_blocked.png`

```sql
INSERT INTO oltp_basket_line VALUES (0, '2019-02-18 23:59:59', 6743054, 600);
ROLLBACK;
```

You should see: Run the INSERT and capture the error message. **Then run ROLLBACK**, so the test order is removed.

### `32_t43_function.png`

```sql
SELECT i.item_id, left(i.item_name, 20) AS item_name, t.units,
       fn_repeat_buyer_level(t.item_key) AS repeat_buyers
FROM (SELECT f.item_key, SUM(f.quantity) AS units
        FROM fact_order_line f
        JOIN dim_item     i ON i.item_key     = f.item_key
        JOIN dim_category c ON c.category_key = i.category_key
       WHERE c.cid1_name_en = 'Cleaning & Paper'
       GROUP BY f.item_key
       ORDER BY units DESC
       LIMIT 5) t
JOIN dim_item i ON i.item_key = t.item_key
ORDER BY t.units DESC;
```

You should see: 5 rows, High to Low.

### `33_t44_complex.png`

```sql
SELECT c.cid1_name_en                 AS category,
       COUNT(*)                       AS order_lines,
       ROUND(SUM(f.gross_amount), 0)  AS revenue_yuan,
       COUNT(DISTINCT f.user_key)     AS buyers,
       ROUND(AVG(i.listed_price), 0)  AS avg_price,
       CASE WHEN SUM(f.gross_amount) >= 5000000 AND AVG(i.listed_price) >= 150 THEN 'Invest'
            WHEN SUM(f.gross_amount) >= 1500000 THEN 'Monitor'
            ELSE 'Urgent Review'
       END                            AS action
FROM fact_order_line f
JOIN dim_date     d ON d.date_key     = f.date_key
JOIN dim_item     i ON i.item_key     = f.item_key
JOIN dim_category c ON c.category_key = i.category_key
WHERE d.year = 2018 AND d.quarter = 4
  AND f.year_month BETWEEN 201810 AND 201812
  AND i.listed_price IS NOT NULL
GROUP BY c.cid1_name_en
ORDER BY revenue_yuan DESC;
```

You should see: 38 rows. Show at least the first 5, with Home Appliances on top.

### `34_t45_rollup.png`

```sql
SELECT COALESCE(c.cid1_name_en, 'All categories') AS category,
       COALESCE(i.price_band, 'All prices')       AS price_band,
       COUNT(*)                                   AS order_lines,
       SUM(f.quantity)                            AS units,
       ROUND(SUM(f.gross_amount), 0)              AS revenue_yuan
FROM fact_order_line f
JOIN dim_date     d ON d.date_key     = f.date_key
JOIN dim_item     i ON i.item_key     = f.item_key
JOIN dim_category c ON c.category_key = i.category_key
WHERE d.year = 2018
  AND i.price_band <> 'Unknown'
GROUP BY ROLLUP (c.cid1_name_en, i.price_band)
HAVING SUM(f.quantity) >= 5000
ORDER BY revenue_yuan DESC;
```

You should see: All categories, All prices, 270,248,738 on top.

### `35_t46_view.png`

```sql
SELECT *
FROM vw_monthly_category_revenue
WHERE year_month = 201811
ORDER BY revenue_yuan DESC
LIMIT 5;
```

You should see: 5 rows.

### `36_t47_window.png`

```sql
WITH monthly AS (
    SELECT f.year_month, c.cid1_name_en AS category, SUM(f.gross_amount) AS revenue
    FROM fact_order_line f
    JOIN dim_item     i ON i.item_key     = f.item_key
    JOIN dim_category c ON c.category_key = i.category_key
    WHERE f.year_month BETWEEN 201803 AND 201901
    GROUP BY f.year_month, c.cid1_name_en
), growth AS (
    SELECT category, year_month, revenue,
           LAG(revenue) OVER (PARTITION BY category ORDER BY year_month) AS previous
    FROM monthly
)
SELECT category, year_month,
       ROUND(revenue, 0)                              AS revenue_yuan,
       ROUND(previous, 0)                             AS previous_month,
       ROUND(100 * (revenue - previous) / previous, 1) AS growth_pct
FROM growth
WHERE category = 'Mobile Phones'
ORDER BY year_month;
```

You should see: 11 rows, November 67.3.

## Batch 7: dataset page (browser)

### `37_dataset_page.png`

Open https://github.com/guyulongcs/IJCAI2019_HGAT and capture the description and the Statistics table.
