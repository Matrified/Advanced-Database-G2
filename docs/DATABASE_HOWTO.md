# Database How-To (for the group and the viva)

Simple guide to open the project database, look at the data, run the project queries, and set the
same thing up on another teammate's computer.

## 1. What is running where

| Piece | Value |
|---|---|
| Database engine | openGauss 7.0.0-RC3 (PostgreSQL-like) |
| Where it runs | Docker container named `og7e` on this PC |
| Database name | `cit6234` |
| Port | `5432` on localhost (127.0.0.1) |
| Admin user inside container | `omm` (used by `gsql`; no password because it uses the local socket) |
| Host user for Python | `student` (password is stored in the environment variable `CIT_DB_PASSWORD`, not in Git) |
| Project folder | `C:\Users\hadia\Desktop\CLASSWORK\2630  (Current Classwork)\Advanced Database\Assignment 1` |

Tables live in the `public` schema. The list of tables:

| Area | Tables |
|---|---|
| Staging (row-store) | `stg_user`, `stg_order`, `stg_item`, `etl_reject_log`, `etl_fix_log` |
| OLTP 3NF (row-store) | `oltp_user`, `oltp_category`, `oltp_item`, `oltp_basket`, `oltp_basket_line` |
| Warehouse dimensions (column-store) | `dim_date`, `dim_time`, `dim_user`, `dim_category`, `dim_item` |
| Warehouse fact (column-store) | `fact_order_line` (1,458,161 rows) |
| Task 4 tables | `report_monthly_category`, `order_audit_log`, `fact_order_line_row`, `fact_order_line_col`, `fact_order_line_mot`, `fact_order_line_part` |
| Task 6 (vector) | `rag_documents` (17,628 rows, `embedding VECTOR(384)`) |
| View | `vw_monthly_category_revenue` |

## 2. Start the database

1. Open **Docker Desktop** and wait until it says running. (Or run `docker start og7e` in a terminal.)
2. Check it: `docker ps` must show `og7e` with status `Up`.
3. If the PC was restarted, the container stops. Data is kept inside the container, so it is still there.

## 3. Open the database shell (the easy way)

Open **Git Bash** in the project folder and run:

```bash
docker exec -it og7e bash -c 'su - omm -c "gsql -d cit6234 -p 5432"'
```

You will see the prompt `cit6234=#`. Type SQL and press Enter. End each statement with `;`.

Useful gsql commands:

| Command | What it does |
|---|---|
| `\l` | list databases |
| `\dt` | list tables |
| `\d+ fact_order_line` | show the columns and the storage type of one table |
| `\di rag_documents*` | list the indexes of the RAG table |
| `\x` | switch on/off one-row-per-line display for long rows |
| `\q` | quit |

## 4. Test that the warehouse is loaded

Type these in `cit6234=#`:

```sql
SELECT COUNT(*) FROM fact_order_line;          -- 1458161
SELECT COUNT(*) FROM dim_date;                 -- 366
SELECT COUNT(*) FROM dim_item;                 -- 537599
SELECT COUNT(*) FROM rag_documents;            -- 17628
SELECT * FROM dim_date WHERE is_holiday = TRUE;          -- 31 rows
SELECT COUNT(*) FROM fact_order_line WHERE gross_amount IS NULL;  -- 125587
```

## 5. Run a project script without opening the shell

Every `sql/` file has a helper. From Git Bash in the project folder:

```bash
bash scripts/etl/gsql_run.sh sql/analytical_queries/02_complex_query.sql logs/my_test.out
cat logs/my_test.out
```

`gsql_run.sh` copies the SQL file into the container and runs it with gsql as `omm`, then writes
the result to the second file. You can use any file name for the output.

## 6. Look at the data in a table tool (optional, nice for screenshots)

DBeaver or pgAdmin can connect to openGauss like PostgreSQL:

- Host: `127.0.0.1`, Port: `5432`, Database: `cit6234`
- User: `student`, Password: the value of `CIT_DB_PASSWORD` (ask Hadi)
- If DBeaver asks for a driver, use the PostgreSQL driver.

Python scripts connect the same way:

```python
import os, psycopg2
conn = psycopg2.connect(host="127.0.0.1", port=5432, dbname="cit6234",
                        user="student", password=os.environ["CIT_DB_PASSWORD"])
```

## 7. The main tables in one minute (viva explanation)

- **`oltp_*` (3NF, row-store)**: the operational model. `oltp_basket_line` is the associative
  entity that solves the many-to-many between `oltp_basket` and `oltp_item`; it holds `quantity`.
  A basket is one user + one timestamp because the JD data has no order ID.
- **`dim_*` (column-store)**: the five dimensions. `dim_date` has 366 rows and 31 China public
  holidays; `dim_time` 24 hours; `dim_user` 100,000 users with surrogate `user_key`;
  `dim_category` 3,299 categories; `dim_item` 537,599 items with surrogate `item_key` and
  `category_key` (0 = Unknown).
- **`fact_order_line` (column-store)**: grain = one item bought by one user in one basket.
  `quantity` and `gross_amount` (quantity x listed price) are additive measures;
  `unit_price` is non-additive. 125,587 rows have NULL `gross_amount` because the listed price
  is missing (84,997 known items with no price + the Unknown item rows).
- **Task 4 objects**: `sp_monthly_category_report(year_month, min_revenue)` fills
  `report_monthly_category`; trigger `trg_flag_large_order` writes `order_audit_log` above 100
  units and blocks above 500; `fn_item_performance(item_key)` returns Best seller / Steady seller /
  Slow mover; view `vw_monthly_category_revenue` answers monthly category revenue; window query
  uses LAG and RANK.
- **`rag_documents`**: 645 Wikipedia articles cut into 17,628 chunks, each with a 384-number
  embedding from `all-minilm`. Two indexes: HNSW (`vector_l2_ops`, m=16, ef=64) for vector search
  and BM25 on `content` for keyword search. Vector search orders by `<->` (L2 distance), BM25 uses
  `<&>` with the hint `/*+ indexscan(rag_documents idx_rag_bm25) */`.

## 8. Set up the same database on a teammate's computer

1. Install **Docker Desktop**, **Git**, **Python 3.14**, and **Ollama** (models: `ollama pull all-minilm`
   and `ollama pull deepseek-r1:1.5b`).
2. Clone the repository: `git clone https://github.com/Matrified/Advanced-Database-G2.git`.
3. Download the JD dataset into `data/raw/JD_IJCAI 19/` (link in `README.md`). It is not in Git.
4. Start an openGauss 7.0.0-RC3 container named `og7e` with port 5432 published, then inside the
   container set `enable_incremental_checkpoint = off` and `enable_mot_server = on`, restart, create
   database `cit6234`, and create user `student` with rights on schema `public`.
5. Run the pipeline in order (see `docs/IMPLEMENTATION_GUIDE.md` section 3):
   cleaning -> staging -> OLTP -> dimensions/fact -> verify -> Task 4 objects -> benchmarks ->
   Task 6 scripts.
6. Set the password variable before running Python scripts: `export CIT_DB_PASSWORD='...'`.
7. Check: `SELECT COUNT(*) FROM fact_order_line;` must return 1458161.

## 9. Common problems

| Problem | Fix |
|---|---|
| `docker ps` shows nothing | Open Docker Desktop and wait; run `docker start og7e` |
| `gsql: command not found` | You are outside the container; use the `docker exec ... su - omm ...` command |
| Python: `connection refused` | Container is stopped or port 5432 not published |
| Python: `password authentication failed` | `CIT_DB_PASSWORD` not set or wrong user (`student`) |
| `Forbid remote connection with initial user` | Do not connect as `omm` from the host; use `student` or gsql inside the container |
| BM25 query error "No BM25 index is used to the scan" | Add the hint `/*+ indexscan(rag_documents idx_rag_bm25) */` |
