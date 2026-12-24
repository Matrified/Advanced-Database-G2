# Implementation Log

One entry per completed step. Newest last.

| Date | Step | Result | Evidence |
|---|---|---|---|
| 2026-12-24 | Read the four reference files and extracted text | Done | `.audit/` |
| 2026-12-24 | Created the project folder structure and copied references | Done | `references/`, `docs/` |
| 2026-12-24 | Checked Docker, Ollama, Python, memory and network | Done | this file, `DATASET_RECOMMENDATION.md` §4 |
| 2026-12-24 | Wrote reference audit, rubric tracker, dataset report | Done | `docs/` |
| 2026-12-24 | New rule: no synthetic data; Chinese dataset preferred | Recorded | `docs/DATASET_RECOMMENDATION.md` v2 |
| 2026-12-24 | Verified JD.com IJCAI 2019 source, GitHub, Drive folder, Readme | Done | `.audit/`, `data/raw/JD_IJCAI19_Readme.md` |
| 2026-12-24 | Downloaded full zip (1,182,507,621 bytes) and sample; SHA-256 saved | Done | `data/raw/JD_IJCAI19.zip`, `data/metadata/sha256_zip.txt` |
| 2026-12-24 | Unpacked 4 files (4.45 GB); row counts match README | Done | `data/raw/JD_IJCAI 19/` |
| 2026-12-24 | Profiled orders, users, items; found 6 data quality issues | Done | `data/metadata/profile_jd.json` |
| | **Group confirms JD.com IJCAI 2019 as the dataset** | WAITING | |
| | Start openGauss 7.0.0 container and verify DataVec, BM25, MOT | | |
| 2026-12-24 | Docker up; existing container og7e (openGauss 7.0.0-RC3 build 01b7e318) started | Done | `logs/` |
| 2026-12-24 | Added `enable_incremental_checkpoint = off`, `enable_mot_server = on` to postgresql.conf (backup kept) and restarted | Done | container config |
| 2026-12-24 | Created database cit6234; tested column-store, DataVec HNSW, BM25 (needs indexscan hint), MOT (NOT NULL index columns, NUMERIC aggregate limit) | Verified | `logs/02_feature_check.out` |
| 2026-12-24 | Cleaning script: 1,458,161 valid order rows (337 duplicate rows rejected, 12,005 timestamps fixed); 537,598 ordered items kept; 98 bad item lines rejected | Done | `data/cleaned/`, `data/rejected/`, `data/metadata/clean_summary.json` |
| 2026-12-24 | Found 692 ordered items have no item_info record (2,856 order rows) - mapped to Unknown item (key 0) and logged | Done | `data/metadata/orphan_check.json`, `etl_fix_log` |
| 2026-12-24 | Built dim_date from China State Council 2018/2019 holiday schedules: 366 days, 31 holiday dates | Done | `data/cleaned/dim_date.csv` |
| 2026-12-24 | Loaded staging, 3NF (oltp_*), dims and fact: fact 1,458,161; dim_user 100,000; dim_item 537,599; dim_category 3,299; dim_date 366 | Verified | `logs/etl_verify.out` |
| 2026-12-24 | Task 2.3 checks: 31 holidays, Q1 12 / Q2 9 / Q3 3 / Q4 7; holiday 3,422 lines/day vs weekday 4,004 vs weekend 4,119 | Verified | `logs/task2_date_dimension.out` |
| 2026-12-24 | Task 4.1-4.7 objects created and run (procedure uses report table; trigger blocks >500 units and logs >100 units; rolled-back demo) | Verified | `logs/task4_*.out` |
| 2026-12-24 | Task 4.8 benchmarks (median of 3 runs, ms): Q1 row 398 / column 40 / MOT 433; Q2 123 / 27 / 178; Q3 755 / 61 / 810 | Verified | `evidence/benchmarks/task4_8_storage_times.csv` |
| 2026-12-24 | Task 5 stages (ms): baseline 2,855; indexes 2,948; partitions 3,157; both 2,896. Supplement query_dop=4: 404 / 287 | Verified | `evidence/benchmarks/task5_*.csv` |
| 2026-12-24 | Task 6 corpus: NQ QA 2,477 questions; 645 Wikipedia articles (one saved revision per title) downloaded to data/raw/nq | Done | `data/raw/nq/`, `logs/nq_fetch.log` |
| 2026-12-24 | Created DB user student for Python access (omm is blocked from remote login); password kept in env CIT_DB_PASSWORD | Done | - |
| 2026-12-24 | Created rag_documents VECTOR(384), loaded 17,628 chunks embedded with Ollama all-minilm (126.6 s) | Done | `evidence/rag/rag_setup_summary.json` |
| 2026-12-24 | HNSW with vector_cosine_ops crashed server RC3 (exit 137, tested 10 rows) - used vector_l2_ops; BM25 index on content | Verified | `logs/task6_rag_indexes.out` |
| 2026-12-24 | Task 6.4 eval (100 held-out NQ): vector Recall@5 0.95 MRR 0.8903 NDCG@10 0.6658; BM25 0.93 0.8004 0.5544; 5 vector misses | Verified | `evidence/rag/eval_metrics.json`, `logs/task6_eval.log` |
| 2026-12-24 | Task 6.3 RAG demo (deepseek-r1:1.5b, 3 questions with/without context): Halley's comet fixed (2039 -> mid-2061) | Verified | `evidence/rag/rag_examples.md` |
| 2026-12-24 | Generated report figures (ERD, star schema, ETL flow, benchmark charts, RAG chart) from real data | Done | `report/figures/`, `scripts/report/01_make_figures.py` |
| 2026-12-24 | Rebuilt report with Heading styles, TOC field, 21 tables, 34 figures/placeholders (28 screenshots pending); Word updates the TOC and exports a 31-page PDF | Done | `report/final/` |
| | Group: capture screenshots per evidence_register.csv, fill 3 student IDs, write 4 reflections, sign statement | WAITING | `evidence/evidence_register.csv` |
