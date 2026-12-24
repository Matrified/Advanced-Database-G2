# CIT6234 Advanced Database - Assignment 1 (Group G2 TT1L)

OpenGauss data warehouse project built on the real **JD.com IJCAI 2019** e-commerce dataset and a
Natural Questions RAG system.

- Course: CIT6234 Advanced Database, Trimester 2630, Multimedia University
- Tutorial section: TT1L, lecturer: Dr. Neoh Hoo Thye
- Group 2 members: HADI ABDULLA (242UC243PP), LEE XIN WEI (251UC2517T),
  TEOH XING RU (263UC243Z9), TOH SHI JUN (252UC254RW)
- GitHub repository: https://github.com/Matrified/Advanced-Database-G2

## What the project contains

| Task | What was done | Where |
|---|---|---|
| 1 | Case study (JD.com), 4 business processes, 3NF ERD with associative entity `oltp_basket_line`, star schema design | `sql/oltp/`, `sql/dimensions/`, `sql/fact_tables/`, `diagrams/` |
| 2 | Dimensional model: grain = one item bought by one user in one basket, `dim_date` with 31 China public holidays, `dim_time`, `dim_user`, `dim_category`, `dim_item`, `fact_order_line` | `sql/dimensions/`, `sql/fact_tables/`, `scripts/cleaning/02_build_dim_date.py` |
| 3 | ETL: cleaning rules, reject/fix logs, staging, OLTP load, warehouse load, verification | `scripts/cleaning/`, `scripts/etl/`, `sql/etl/`, `logs/` |
| 4 | Stored procedure, trigger, function, complex query, ROLLUP, view, window functions; row vs column vs MOT benchmark | `sql/procedures/`, `triggers/`, `functions/`, `analytical_queries/`, `storage_benchmarks/`, `evidence/benchmarks/` |
| 5 | Optimisation: indexes, RANGE partitions, local indexes, `query_dop = 4` test | `sql/optimisation/`, `scripts/etl/05_bench_task5.py`, `06_bench_task5_dop.py` |
| 6 | RAG on Natural Questions: 645 Wikipedia articles, 17,628 chunks, all-minilm 384-d embeddings, openGauss HNSW + BM25 indexes, evaluation of 100 held-out questions | `scripts/rag/`, `sql/vector_rag/`, `evidence/rag/` |
| 7 | Report, diagrams, guides, evidence register | `report/`, `diagrams/`, `docs/`, `evidence/` |

## Key verified numbers

- Raw `user_order`: 1,458,498 rows; rejected: 435 (337 duplicate + 98 malformed); fixed timestamps: 12,005
- Cleaned and loaded fact rows: **1,458,161**; period 2018-02-18 to 2019-02-18 (366 days)
- Dimensions: `dim_date` 366, `dim_time` 24, `dim_user` 100,000, `dim_category` 3,299, `dim_item` 537,599
- Total gross amount (listed price estimate): 329,628,822.65 CNY
- Task 4.8 medians (ms): Q1 row 398.26 / column 40.33 / MOT 433.23; Q2 123.29 / 27.46 / 177.92; Q3 754.56 / 60.61 / 810.32
- Task 5 medians (ms): baseline 2,854.93; indexes 2,948.49; partitions 3,157.26; both 2,896.43; with `query_dop = 4`: 404.27 and 287.08
- Task 6 (100 questions): vector Recall@5 0.95, MRR 0.8903, NDCG@10 0.6658; BM25 0.93, 0.8004, 0.5544

Sources: `logs/`, `evidence/benchmarks/`, `evidence/rag/eval_metrics.json`.

## Repository structure

```text
diagrams/source/       editable .drawio files (3NF ERD, star schema, ETL, RAG architecture)
diagrams/exports/      PNG (2x), SVG and PDF exports of the diagrams
sql/                   openGauss SQL: staging, oltp, dimensions, fact_tables, etl,
                       analytical_queries, procedures, triggers, functions,
                       storage_benchmarks, optimisation, vector_rag
scripts/cleaning/      JD.com cleaning and date dimension builder
scripts/etl/           gsql runner and benchmark scripts
scripts/rag/           NQ corpus fetch, vector table loader, evaluation, RAG demo
scripts/report/        diagram generator, report builder, Word export helpers
scripts/docs/          worksheet and evidence guide generators
logs/                  gsql output of every run
evidence/              evidence register, benchmarks, RAG results, selected screenshots
report/final/          final report DOCX and PDF
docs/                  implementation guide, viva guide, capture guides, checklists
```

## Setup (another computer)

1. **Data** (not in Git, 5.3 GB): download the JD.com IJCAI 2019 dataset
   (https://github.com/guyulongcs/IJCAI2019_HGAT, research use only) into
   `data/raw/JD_IJCAI 19/`. Natural Questions subset is fetched by
   `python scripts/rag/01_fetch_nq_corpus.py`.
2. **openGauss**: Docker container named `og7e`, openGauss 7.0.0-RC3, database `cit6234`, port 5432.
   Settings needed: `enable_incremental_checkpoint = off`, `enable_mot_server = on`.
   Create db user `student` for Python scripts and export its password as `CIT_DB_PASSWORD`
   (never commit the password).
3. **Python 3.14 packages**: `psycopg2-binary`, `python-docx`, `matplotlib`, `openpyxl`, `pymupdf`,
   `pillow`. **Ollama** models: `all-minilm`, `deepseek-r1:1.5b`.
4. Load the warehouse in the order in `docs/IMPLEMENTATION_GUIDE.md` section 3.
5. Rebuild the report: `python -W ignore scripts/report/02_build_report.py`, then update the TOC
   and export the PDF with Word (commands in `docs/IMPLEMENTATION_GUIDE.md` section 3 step 9).
   Diagrams: `python scripts/report/03_make_diagrams.py` then
   `bash scripts/report/03b_export_diagrams.sh` (needs draw.io desktop).

## Documentation

- `docs/IMPLEMENTATION_GUIDE.md` - environment, run order, key numbers, export procedure
- `docs/VIVA_PREPARATION.md` - viva questions and answers, database explanation
- `docs/SCREENSHOT_CAPTURE_GUIDE.md` - every screenshot S01-S31 with exact commands
- `docs/MANUAL_EVIDENCE_GUIDE.md` - hand-drawn ERD, handwritten grain worksheet, signed statement
- `docs/REFLECTIONS_GUIDE.md` - four reflection drafts and facts to confirm
- `docs/GIT_EVIDENCE_GUIDE.md` - how members record genuine GitHub contributions
- `docs/FINAL_SUBMISSION_CHECKLIST.md` - what remains before upload
- `CONTRIBUTIONS.md`, `docs/MEETING_LOG.md`, `docs/RUBRIC_TRACKER.md`

## Status of the submission

The report PDF is built and styled, the diagrams are redesigned, and the code, SQL and data are
complete. Still required from the group: hand-made evidence (S02, S05, S31), computer screenshots
S01, S03, S04, S06-S30, member confirmation of reflections and contributions, and the eBwise
upload before 27 December 2026, 11:59 p.m. See `docs/FINAL_SUBMISSION_CHECKLIST.md`.
