# Viva Preparation — G2 TT1L

Short answers for the questions a lecturer is likely to ask. Every number here is from a saved output
(see `docs/IMPLEMENTATION_GUIDE.md` §4 for the source file of each number).

## 1. Dataset and business case

**Q: What data do you use and where is it from?**
JD.com e-commerce data from the IJCAI 2019 paper "HGAT: Hierarchical Graph Attention Network for Fake
News Detection"? No — from the JD Data Science Lab dataset published with IJCAI 2019 (GitHub
guyulongcs/IJCAI2019_HGAT). It has 100,000 randomly sampled users, 1,458,498 order rows, 52,983,323 click
rows and item information. Time period: 18 Feb 2018 to 18 Feb 2019. Licence: research purpose only.

**Q: Is the data real or synthetic?**
Real JD.com behaviour. No row is made up. We only clean it (fix 12,005 broken timestamps, remove 337
duplicates) and derive columns (year_month, age_band, holiday flags). The holiday calendar is the
official China State Council schedule (31 holiday dates in the period).

**Q: Why is this a good data warehouse case?**
It is large (1.46 M order lines), it is a sales process with clear measures (quantity, amount) and
clear dimensions (date, time, user, item, category), and managers need monthly category reports,
customer segments and demand patterns around holidays. It is OLAP-style analysis, not only OLTP.

**Q: What did the source data not contain, and how did you handle it?**
No order ID: we defined a basket as one user at one timestamp (the source has one row per item per
basket). No order-time price: `price` is the listed price, so `gross_amount` is an estimate. 692 ordered
items (2,856 order rows) have no item_info record: they are mapped to Unknown item (key 0) and logged.
84,997 order rows (15.7 %) have no price: amount stays NULL, not zero.

## 2. Model and grain

**Q: State the grain of your fact table.**
One row = one item bought by one user in one basket (one JD user_order row). The unique row key is
(user_id, basket datetime, item_id).

**Q: What would you lose at a higher grain, such as one row per basket?**
Item-level price and category detail. You could not report revenue by category or by product, and
`unit_price` would not be additive.

**Q: Why do you have 5 dimensions?**
Date (calendar + China holidays), time of day (hour, period, peak), user (gender, age band), item
(price band, brand), category (3 catalogue levels). `dim_item` references `dim_category`, so it
snowflakes slightly, but keeping category separate avoids repeating category names in every item row.

**Q: Classify the facts.**
`quantity` is additive. `gross_amount` is additive (and `unit_price` is non-additive).
No semi-additive measure is stored in the fact; any balance-style measure would be semi-additive.
`year_month` is a partition key, not a measure.

**Q: Show 1NF, 2NF, 3NF.**
1NF: every column is atomic (no lists inside a field). 2NF: in `oltp_basket_line` the key is
(user, datetime, item); `quantity` depends on the whole key. 3NF: item description and price sit in
`oltp_item`, not in the order line; category names sit in `oltp_category`; no non-key column depends
on another non-key column. The M:N between basket and item is resolved by `oltp_basket_line`.

**Q: Design change and reason?**
The first draft stored `item_name`, `cid1_name` and `price` inside the order line. We moved them out
into item and category tables to remove repeating groups (1NF/2NF) and update anomalies. We also added
`user_key` and `item_key` surrogate keys because natural IDs appear in several source files.

## 3. ETL and data quality

**Q: Describe your ETL.**
Extract: Python reads the raw JD text files. Transform: split fields, fix 12,005 truncated datetimes
(`2018-06-17 15:25:` → `:00`), reject 337 duplicate (user, item, datetime) rows and 98 broken-quote
lines, keep NULL prices, derive year_month and band columns, build 5 dimensions with surrogate keys.
Load: gsql COPY into staging, then 3NF tables, dimensions and the column-store fact. Verify: row counts
match staging = fact = 1,458,161; all four orphan checks return 0; date range 20180218–20190218.

**Q: Which data quality issue did you find?**
Three. (1) A truncated time string repeated 12,005 times, fixed and logged in fix_log.csv.
(2) 337 duplicate rows, rejected to reject_log.csv. (3) 692 ordered items with no item_info record
(2,856 fact rows), mapped to Unknown item key 0 so that the orphan check returns 0.
(4) 15.7 % of ordered items have no listed price: kept as NULL, so sums ignore them honestly.

## 4. openGauss features (Tasks 2.5 and 4)

**Q: How do you prove the tables are column-store?**
`\d+ fact_order_line` shows ORIENTATION=COLUMN in the options. All five dimensions and the fact use
`WITH (ORIENTATION = COLUMN)`.

**Q: Stored procedure (4.1)?**
`sp_monthly_category_report(p_year INT, p_month INT)` aggregates fact by category for one month and
writes to `report_monthly_category`. Output example: Nov 2018 top category 家用电器 (home appliances)
11,974,338.31 CNY, then 电脑、办公 6,643,046.86, 手机通讯 4,208,295.32.

**Q: Trigger (4.2)?**
`trg_flag_large_order` fires BEFORE INSERT ON `oltp_basket_line`. Quantity > 500 raises an error
(shown: quantity 600 rejected); quantity > 100 writes a FLAGGED_FOR_REVIEW row to `order_audit_log`.
Demo uses a rolled-back transaction: 0 → 1 → 0 rows.

**Q: Function (4.3)?**
`fn_item_performance(item_key INT)` returns a label like Best seller / Steady / Slow mover from sales
volume and amount.

**Q: View (4.6)?**
`vw_monthly_category_revenue` joins fact, date and category to give month × category revenue; it has
a COMMENT ON VIEW with the business question. Managers can query the view without joins.

**Q: Advanced SQL (4.7)?**
LAG and RANK: month-over-month growth by category. Example: 食品饮料 in Nov 2018 grew 77.4 % against
Oct 2018.

## 5. Storage benchmark (Task 4.8)

**Q: What did you compare and how?**
The same three queries on the same data in three engines: row-store table, column-store table, and a
MOT table. All three tables have the same columns and DOUBLE PRECISION amounts (MOT rejects large
NUMERIC aggregates). Each query ran 4 times, we take the median of the `Total runtime` from EXPLAIN
ANALYZE.

**Q: Results?**
Q1: 398.26 / 40.33 / 433.23 ms (row/column/MOT). Q2: 123.29 / 27.46 / 177.92 ms. Q3: 754.56 / 60.61 /
810.32 ms. Column-store is about 10–12 times faster on these scans. MOT is the slowest for scans
because it is an in-memory engine for short, high-contention point operations, not for large
aggregations.

**Q: Recommendation?**
Use column-store for fact tables and dimensions used in scans and aggregations, MOT only for small
hot tables with short primary-key operations, and row-store for normal OLTP tables.

## 6. Performance optimisation (Task 5)

**Q: What did you test?**
A 3-month aggregation with COUNT(DISTINCT user) on the fact. Four stages, median of 4 runs:
baseline 2,854.93 ms; indexes only 2,948.49 ms; partitions only 3,157.26 ms; both 2,896.43 ms.
None gives the 40 % target.

**Q: Why?**
The plan shows partition pruning works (Iterations 3, Selected Partitions 9..11). The bottleneck is not
the table scan (about 42 ms); it is the `Vector Sort` + `Vector Sort Aggregate` needed for
`COUNT(DISTINCT user_key)`. The index we added did not remove that sort. With `SET query_dop = 4`
(parallel execution), the indexed query drops to 404.27 ms and the partitioned+indexed query to
287.08 ms — about 90 % faster than baseline. So the main gain comes from parallel execution
(parallel aggregate), not from indexes alone.

## 7. Vector search and RAG (Task 6)

**Q: Why semantic search and not only BM25?**
BM25 needs the exact words. A question like "who determines the size of the supreme court" may not
match the article wording, while an embedding finds the topic by meaning. We compare both on the same
corpus so the data shows the difference.

**Q: Corpus and pipeline?**
Natural Questions (UDA retrieval subset, 2,477 questions) with their 645 source Wikipedia articles
(one saved revision per article). Articles are split into ~1,000-character chunks with 150-character
overlap. Each chunk is embedded with `all-minilm` (384 dims) through Ollama and stored in the openGauss
DataVec column `VECTOR(384)`. Indexes: HNSW (m=16, ef_construction=64, operator class vector_l2_ops)
and BM25 on the content. Note: this openGauss 7.0.0-RC3 build crashes the server (exit 137) when an
HNSW index is built with vector_cosine_ops, even on 10 rows; vector_l2_ops works, and because
all-minilm vectors have unit length the L2 order equals the cosine order.
Retrieval → top 3 chunks → prompt → local LLM `deepseek-r1:1.5b` → answer.

**Q: How did you evaluate?**
100 held-out questions with a fixed seed (42). A chunk is relevant if its article title equals the
gold article of the question. Results: vector Recall@5 0.95, MRR 0.8903, NDCG@10 0.6658; BM25
Recall@5 0.93, MRR 0.8004, NDCG@10 0.5544. Mean query time: vector 3.51 ms, BM25 1.64 ms (vector
time excludes the embedding call). Vector missed the gold article in 5 of 100 questions; in 3 of
those BM25 found it (the two FIFA World Cup hosts questions and the Grey's Anatomy actress question).
See `evidence/rag/eval_metrics.json`.

**Q: Failure case?**
Vector missed 5 of 100 questions. In 3 of them BM25 hit: 'where was the last world cup tournament
held' and 'where were the last 4 world cups held' (gold 'FIFA World Cup hosts') and 'who plays
allison clark on grey's anatomy' (gold 'Liza Weil'). Reason: the vector search returns a chunk about
one tournament or one related actress, while the question is about a list across events; BM25 matched
the exact words. The other two misses: 'who is the actor who plays david budd' (gold 'Richard
Madden', top result 'David Bailie') and 'who played harry in the amazing spider man 2' (gold 'Dane
DeHaan', top result 'Spider-Man in film'). In the RAG demo the Supreme Court size question showed a
retrieval failure: the retrieved chunks (1, 11, 0) did not contain 'Congress added justices', and the
LLM correctly said the context does not contain the answer.

**Q: BM25 vs vector?**
BM25 gives exact high scores when the question words appear in the text (names, dates, titles), vector
search handles paraphrases. The report table has the real numbers for both.

## 8. Traps to avoid in the viva

- Do not say the price is the order price. It is the listed price (estimate).
- Do not say every item is in item_info. 692 are Unknown (key 0).
- Do not say the optimisation reached 40 % with indexes. It did not. Parallel execution did.
- Do not claim a screenshot that is not in `evidence/selected/`.
- State numbers exactly as in `docs/IMPLEMENTATION_GUIDE.md` §4.
