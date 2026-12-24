# Dataset Selection Report — Tasks 1–5

Date: 24 December 2026. Version 2 (replaces version 1, which recommended UCI Online Retail II).

New rule from the lecturer: **no synthetic data**. Every record must come from a real, traceable
source. Derived tables (3NF, star schema, dimensions, facts) are allowed because they reorganise real
records. Calendar and public-holiday reference data are allowed. The lecturer also prefers a genuine
Chinese dataset.

---

## 1. Decision

**Recommended dataset: JD.com IJCAI 2019 (repo name `IJCAI2019_HGAT`).**
Status: downloaded, unpacked and profiled on this computer on 24 Dec 2026. Evidence in section 3.

**Fallback: UCI Online Retail II.** It is also genuine (not synthetic). Use it only if the JD.com
data is rejected for academic use or a field problem blocks the design.

---

## 2. Provenance chain (who made the data and how it is published)

| Step | Evidence |
|---|---|
| Research paper | Chen, Gu, Ren, He, Xie, Guo, Yin, Zhang. "Semi-supervised User Profiling with Heterogeneous Graph Attention Networks." IJCAI 2019, pages 2119–2125. https://www.ijcai.org/proceedings/2019/293 |
| Who collected it | JD Data Science Lab (the authors did the work during an internship at JD). The paper says: "we collect a large scale real-world dataset from JD.com". |
| Publication of the data | GitHub repo `guyulongcs/IJCAI2019_HGAT`, folder `JD_IJCAI 19_Dataset`, README with statistics and download link |
| Download link | Google Drive folder `10yWoPMBug2cH1xb5bjW3ZT62X9dn38e0` ("JD_IJCAI 19"). Contains `JD_IJCAI 19.zip` (1,182,507,621 bytes), `JD_IJCAI 19_sample.zip` (89,054 bytes), `Readme.md` |
| Access test | HTTP 200 from this computer without login. Folder file list read from the Drive page. |
| Local copy | `data/raw/JD_IJCAI19.zip`, SHA-256 `0fe764f0a89ec295cab2dd5234c022822a278edcc425cfca5188aab26a907e26` |
| Unpacked | `data/raw/JD_IJCAI 19/` — `user` (1.4 MB), `user_order` (70 MB), `item_info` (1.89 GB), `user_click` (2.49 GB) |
| Terms | "This dataset should only be used for research purpose!" It must be cited (READMe). No open licence (for example CC) is stated. |
| Sampling | 100,000 users were **randomly sampled** from JD.com, then all their click and order logs from Feb 2018 to Feb 2019 were collected, plus item metadata for 6.88M items. |
| Anonymisation | User and item identifiers are encrypted/renumbered. No names, addresses, phone numbers or payment data. |

**Disclosure text for the report:** this project uses an anonymised, randomly sampled extract of
real JD.com user activity published for research by JD Data Science Lab (Chen et al., IJCAI 2019).
It covers 100,000 sampled users, not the whole JD.com database. It is not synthetic data.

---

## 3. What we verified in the real files (24 Dec 2026)

Script: `scripts/profiling/01_profile_jd.py`. Output: `data/metadata/profile_jd.json`.

| File | Columns | Rows in README | Rows we counted | Match |
|---|---|---|---:|---|
| `user` | `user_id, gender, age_range` | 100,000 | 100,000 | yes |
| `user_order` | `user_id, item_id, count, datetime, dt` | 1,458,499 | 1,458,498 data rows | yes (header row explains the 1) |
| `user_click` | `user_id, item_id, datetime, dt` | 52,983,324 | 52,983,323 data rows | yes |
| `item_info` | `item_id, cid1, cid2, cid3, cid1_name, cid2_name, cid3_name, brand_code, price, item_name, seg_name` | 6,882,867 | 6,882,866 physical lines | yes |

### Measured facts (not copied from the README)

| Fact | Value |
|---|---|
| Order date range | 2018-02-18 00:03:08 to 2019-02-18 23:58:28 |
| Days with at least one order | 366 |
| Order rows | 1,458,498 |
| Users with at least one order | 66,394 (of 100,000 sampled) |
| Distinct items ordered | 538,290 |
| Distinct baskets (user + same datetime) | 790,172 |
| All ordered items found in `item_info` | 538,290 of 538,290 (0 orphans) |
| User gender values | 0 = 59,500, 1 = 40,500 |
| Age ranges | 13 groups (`16~20` … `61~65`, and similar) |
| Top-level categories (cid1) in ordered items | 40 |
| Ordered-item price, median / mean / min / max (CNY) | 69.0 / 262.49 / 0.01 / 99,999.00 |
| Ordered items with a missing price | 84,344 of 538,290 (15.7%) |
| Items with a missing price (all items) | 2,050,186 of 6,827,234 (30.0%) |
| `user_order` rows with `count <= 0` | 0 |
| `user_order` rows with a user not in `user` | 0 |

### Genuine data quality issues we found (for Task 3.2)

1. **Broken CSV quoting in `item_info`.** 22 lines have an odd number of double quotes, for example
   `14141902418,...,"玄女瓷304不锈钢保温杯...,NULL`. A strict CSV parser merges the next lines into
   one record and loses about 55,600 records. Our strict reader returned 6,827,234 records, but the
   file has 6,882,866 data lines. Handling: split on physical lines, repair or reject the 22 bad
   lines, log them in `etl_reject_log`.
2. **Truncated timestamps in `user_order`.** 12,005 rows end with a colon and no seconds, for example
   `2018-06-17 15:25:`. Handling: repair to `15:25:00` and log as `FIXED_TRUNCATED_SECONDS`, or
   reject. The rows are real; only the seconds are missing.
3. **Missing prices.** 15.7% of ordered items have no `price`. Handling: keep the row in `dim_item`
   with `price = NULL`, set `gross_amount = NULL` in the fact row, and log the row. Do not put 0.
4. **Duplicate order rows.** 337 rows repeat the same `(user_id, item_id, datetime)`. Handling:
   keep the first, log the rest as `DUPLICATE_ORDER_ROW` (amount: 2 rows per case to confirm in ETL).
5. **`dt` does not always match `datetime` in `user_click`.** For example
   `...,2018-06-07 20:42:04,2018-09-28`. Use `datetime` as the time source; never use `dt`.
6. **`price` is the item's listed price, not the order-time price.** The dataset has no order-time
   price and no order ID. `gross_amount = count × price` is an estimate. State this in the report.

---

## 4. Proposed design for the JD.com data (Tasks 1–5)

### 4.1 Entities for the 3NF model (Task 1.3)

| Entity | Key | Main attributes |
|---|---|---|
| `user_account` | user_key | user_id, gender, age_range |
| `item` | item_key | item_id, item_name (Chinese title), seg_name (title keywords), brand_code, price |
| `category` | category_key | cid3, cid3_name, cid2, cid2_name, cid1, cid1_name |
| `brand` | brand_key | brand_code |
| `basket` (an order) | basket_key | user_key, basket_datetime (unique on user + datetime) |
| `basket_line` | line_key | **associative entity** between `basket` and `item`; quantity (`count`), unit price, line amount |
| `click_event` (optional) | click_key | user_key, item_key, click_datetime |

**Many-to-many:** one basket holds many items and one item appears in many baskets. `basket_line`
resolves the relationship. A second many-to-many exists between users and items through clicks.

### 4.2 Business processes (Task 1.2) — three real processes

1. **Sales order capture.** Each `user_order` row is a purchased item with a quantity and a
   timestamp. Attributes: user_id, item_id, count, datetime. Decision: which categories and prices
   drive revenue, and where demand is concentrated.
2. **Browsing and price interest (clickstream).** `user_click` logs 52.98M item views. Attributes:
   user_id, item_id, datetime. Decision: conversion rate and demand signals before purchase.
3. **Product catalogue and pricing maintenance.** `item_info` holds categories (3 levels), brand,
   listed price and keywords. Decision: range gaps, price bands, and which brands to promote.

### 4.3 Task 2 model

- **Selected process:** sales order capture.
- **Grain:** "One row in the fact table represents one item purchased by one user in one basket
  (one `user_order` row at one timestamp)." Rows at this grain: **1,458,498**. Basket-level rows:
  **790,172**. Both are real counts, not estimates.
- **Fact table:** `fact_order_line`. Measures: `quantity` (fully additive), `gross_amount` (additive
  where price exists), `unit_price` (non-additive), `line_count` (always 1). Optional:
  `is_holiday_purchase` (semi-additive flag for analysis only).
- **Dimensions (5):**
  - `dim_date` — day, month, quarter, year, week, is_weekend, is_holiday, holiday_name (China,
    State Council official schedules for 2018 and 2019). 366 dates. Holiday dates inside the window:
    Spring Festival 2018 (partly), Qingming, Labour Day, Dragon Boat, Mid-Autumn, National Day week
    1–7 Oct 2018, New Year 2019, Spring Festival 2019 (4–10 Feb) — more than 10 holiday rows, so the
    Task 2.3 screenshot requirement is met.
  - `dim_user` — gender, age_range, first order date band.
  - `dim_item` — item_id, title, price band, listed price.
  - `dim_category` — the three category levels with names (snowflake from the item).
  - `dim_time` — hour of day (24 rows), useful for evening-peak analysis.

### 4.4 Holiday analysis plan

China public holidays are official (State Council schedule). The `dim_date` holiday list is reference
data and is allowed. We compare order volume on holidays and on ordinary weekdays using real order
rows only. We do not create rows for holidays without orders; we report the true count.

### 4.5 Expected work sizes

| Table | Rows | Note |
|---|---:|---|
| `fact_order_line` | 1,458,498 | full real order log |
| `dim_date` | 366 | calendar reference |
| `dim_user` | 66,394 | users with orders, or all 100,000 |
| `dim_item` | 538,290 | ordered items only (fast and complete for the fact) |
| `dim_category` | count in ETL | three levels from the item file |
| `fact_click` (optional) | 52,983,323 | only if time allows; use column-store |

### 4.6 Performance tasks fit

- Task 4.8 (row vs column vs MOT): 1.46M fact rows fit in memory for MOT. Re-scan the RAM check on the
  day (15.7 GB total, 2.9 GB free at the audit). If MOT cannot hold the full table, use the same real
  subset for all three engines and state it.
- Task 5 (index + partition): partition `fact_order_line` by range on year/month. Real time spread
  covers 13 months (Feb 2018 – Feb 2019), so monthly partitions are balanced.
- Every benchmark uses real rows only. No rows are added to grow the table.

---

## 5. Weighted evaluation under the new rule (out of 100)

| Criterion | Weight | JD.com IJCAI 2019 | Online Retail II |
|---|---:|---:|---:|
| Assignment and rubric suitability | 20 | 17 | 18 |
| Relational modelling and ERD | 15 | 14 | 12 |
| Actual dates and holiday analysis | 15 | 15 | 15 |
| Business processes and KPIs | 10 | 9 | 8 |
| Volume and performance benchmarking | 10 | 10 | 10 |
| Dimensions and fact potential | 10 | 10 | 8 |
| Genuine data quality challenges | 5 | 5 | 5 |
| English-language usability | 5 | 3 | 5 |
| Source reliability and licence | 5 | 4 | 5 |
| Hardware and implementation feasibility | 5 | 3 | 4 |
| **Total** | **100** | **90** | **90** |

Scores are close and honest. The tie breaks in favour of the JD.com data for three reasons:
1. The lecturer requires a genuine Chinese dataset, and the JD data comes directly from JD.com
   through JD Data Science Lab.
2. The model is richer: user demographics, three category levels, brand, title keywords, and a
   separate clickstream process.
3. The volume (1.46M order rows, 52.98M clicks) supports every performance task without any
   synthetic row.

Known weaknesses we accept: Chinese text labels (we keep the original names and add English
dimension labels), no order ID (a basket is user + timestamp), no order-time price (listed price is
used and disclosed), 4.45 GB of raw files.

---

## 6. Other candidates checked

| Candidate | Result |
|---|---|
| **Alibaba O2O Coupon Usage** (Tianchi dataset 59 / 137322) | Genuine Alibaba data, 1,754,884 offline records, 1 Jan – 30 Jun 2016, 539,438 users. Rejected: (a) the Tianchi page requires an Alibaba account login to download; our request returned only the 4 KB page shell; (b) no product, price or quantity, so no sales fact; (c) 6 months only. |
| **Tmall order report** (Tianchi 111551) | Real but only 28,010 rows, one month, 7 columns, and needs student verification to download. Too small. |
| **JD JDATA 2019** (jdata action/shop/product/comment) | Genuine JD data with actions and comments, but the files are shared on Baidu Pan (needs an account) and mirror sites ask for points. Not chosen. |
| **Instacart** | No real dates. Rejected. |
| **dunnhumby Complete Journey** | Day/week indexes only, no dates. Rejected. |
| **FDIC (senior's dataset)** | Genuine, but no Chinese link and no order lines or products. Not chosen. |

---

## 7. Task 6 (unchanged)

Natural Questions via UDA (`orgrctera/uda_nq_qa`), 2,477 Q&A pairs over 645 Wikipedia documents,
CC BY-SA 4.0. Held-out set of 100 questions; local Ollama embeddings; vector vs full-text comparison;
Recall@5, MRR, NDCG. Separate from the transaction data, as the guidelines allow.
