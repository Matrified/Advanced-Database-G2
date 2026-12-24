# Implementation Guide — How to Run and Evidence Everything

One place for: environment, folder map, run order, screenshot commands, and the submission checklist.
All numbers in the report must match the saved outputs in `logs/` and `evidence/`.

## 1. Environment

| Item | Value |
|---|---|
| openGauss | 7.0.0-RC3 in Docker container `og7e`, port 5432, database `cit6234` |
| Container settings | `enable_incremental_checkpoint = off`, `enable_mot_server = on` (backup `postgresql.conf.bak_before_mot`) |
| DB users | `omm` (container only, gsql via `su - omm`), `student` (Python scripts, host 127.0.0.1) |
| Python | 3.14 with `psycopg2-binary`, `python-docx`, `matplotlib`, `openpyxl`, `pymupdf` |
| Embeddings | Ollama 0.40.3, model `all-minilm` (384 dims) |
| LLM for RAG | Ollama model `deepseek-r1:1.5b` |

Run SQL: `scripts/etl/gsql_run.sh <sql-file> <log-file>` (uses the local socket as `omm`, no password).
Start the container if it is stopped: `docker start og7e`.

## 2. Folder map

```
data/raw/JD_IJCAI 19/        original JD files (read-only)
data/raw/nq/                 Natural Questions: nq_qa.jsonl (2,477 questions), nq_docs.jsonl (645 articles)
data/cleaned/                stg_user.csv, stg_order.csv, stg_item.csv, dim_date.csv
data/rejected/               reject_log.csv (435 rows), fix_log.csv (5,000 logged entries of 12,005 fixes)
data/metadata/               profile_jd.json, orphan_check.json, clean_summary.json, sha256_zip.txt
scripts/cleaning/            01_clean_jd.py, 02_build_dim_date.py
scripts/etl/                 gsql_run.sh, 04_bench_storage.py, 05_bench_task5.py, 06_bench_task5_dop.py
scripts/rag/                 01_fetch_nq_corpus.py, 02_build_vector_table.py, 03_evaluate.py, 04_rag_demo.py
scripts/report/              01_make_figures.py (+ report builder)
sql/                         staging, oltp, dimensions, fact_tables, etl, analytical_queries,
                             procedures, triggers, functions, storage_benchmarks, optimisation, vector_rag
logs/                        gsql output of every run (the source of truth for numbers)
evidence/benchmarks/         task4_8_storage_times.csv, task5_optimisation_times.csv, task5_dop_supplement.csv
evidence/rag/                rag_setup_summary.json, eval_metrics.json, eval_questions.csv, rag_examples.md
evidence/evidence_register.csv   list of screenshots you must capture
report/figures/              generated diagrams and charts
report/working/              working docx (backup before every rebuild)
report/final/                final PDF for eBwise
```

## 3. Run order (from a clean database)

1. `python scripts/cleaning/01_clean_jd.py` → `data/cleaned/`, `data/rejected/`
2. `python scripts/cleaning/02_build_dim_date.py` → `dim_date.csv`
3. `bash scripts/etl/load_all.sh` (or run each `sql/*` file in order with `gsql_run.sh`):
   `sql/staging/01_staging_ddl.sql` → `sql/etl/00_load_staging.sql`, `00b_load_dim_date.sql`
   → `sql/oltp/01_oltp_ddl.sql` → `sql/etl/01_load_oltp.sql`
   → `sql/dimensions/01_dimensions_ddl.sql` + `sql/fact_tables/01_fact_ddl.sql`
   → `sql/etl/02_load_dimensions_fact.sql` → `sql/etl/03_verify.sql`
4. Analytical checks: `sql/analytical_queries/01_date_dimension_checks.sql` (Task 2.3)
5. Task 4 objects: procedures → triggers → functions → analytical queries → view
6. Benchmarks: `python scripts/etl/04_bench_storage.py` (Task 4.8), `python scripts/etl/05_bench_task5.py`,
   `python scripts/etl/06_bench_task5_dop.py` (Task 5)
7. Task 6: `sql/vector_rag/01_rag_ddl.sql` → `python scripts/rag/01_fetch_nq_corpus.py`
   → `python scripts/rag/02_build_vector_table.py` → `python scripts/rag/03_evaluate.py`
   → `python scripts/rag/04_rag_demo.py`
8. Figures: `python scripts/report/01_make_figures.py`
9. Report build and PDF export (Windows, Microsoft Word 16):
   - `python scripts/report/02_build_report.py` writes `report/final/G2_TT1L_Assignment 1_final.docx`
     (cover, automatic TOC field placeholder, tasks 1-7, references, appendices; 21 tables;
     34 figures or screenshot placeholders).
   - Copy the docx to the temp folder, update the TOC with Word, then export the PDF, then copy
     both results back to `report/final/`:
     ```
     cp "report/final/G2_TT1L_Assignment 1_final.docx" "$LOCALAPPDATA/Temp/fcopy_final.docx"
     powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/report/02b_update_toc.ps1 -doc "$LOCALAPPDATA/Temp/fcopy_final.docx" -out "$LOCALAPPDATA/Temp/fcopy_final_out.docx"
     powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/report/export_pdf.ps1 -doc "$LOCALAPPDATA/Temp/fcopy_final_out.docx" -pdf "$LOCALAPPDATA/Temp/fcopy_plain.pdf"
     cp "$LOCALAPPDATA/Temp/fcopy_final_out.docx" "report/final/G2_TT1L_Assignment 1_final.docx"
     cp "$LOCALAPPDATA/Temp/fcopy_plain.pdf" "report/final/G2_TT1L_Assignment 1_final.pdf"
     ```
     (Word hangs when it opens this project path or exports in the same session as the TOC
     update, so always work on temp copies. Result: 31 pages, one automatic TOC, updated page
     numbers.)
   - The Task 6 scripts read the database password from the environment variable
     `CIT_DB_PASSWORD` (password of database user `student`); it is not stored in the repo.

## 4. Key verified numbers (use only these in the report)

| Item | Value | Source |
|---|---:|---|
| Raw `user_order` rows | 1,458,498 | `data/metadata/profile_jd.json` |
| Clean order lines loaded | 1,458,161 | `logs/etl_verify.out` |
| Rejected rows logged | 435 (337 duplicate + 98 item lines) | `data/rejected/reject_log.csv` |
| Datetimes fixed | 12,005 (truncated `2018-06-17 15:25:`); first 5,000 logged | `data/metadata/clean_summary.json`, `data/rejected/fix_log.csv` |
| Order rows with NULL price | 84,997 (15.7 % of ordered items) | `data/metadata/clean_summary.json` |
| Ordered items missing in `item_info` | 692 (2,856 order rows → Unknown item, key 0) | `data/metadata/orphan_check.json` |
| Fact rows | 1,458,161 | `logs/etl_verify.out` |
| dim_date / dim_time / dim_user / dim_category / dim_item | 366 / 24 / 100,000 / 3,299 / 537,599 | `logs/etl_verify.out` |
| Data period | 2018-02-18 to 2019-02-18 (366 days) | `logs/etl_verify.out` |
| Holiday dates | 31 (Q1 12, Q2 9, Q3 3, Q4 7) | `logs/task2_date_dimension.out` |
| Lines/day: holiday / weekday / weekend | 3,422.3 / 4,003.6 / 4,119.2 (holiday −14.5 %) | `logs/task2_date_dimension.out` |
| Busiest holiday | 2018-06-18 Dragon Boat Festival, 17,664 lines | `logs/task2_date_dimension.out` |
| Total gross amount (listed price estimate) | 329,628,822.65 CNY | `logs/etl_verify.out` |
| Task 4.8 medians (ms) Q1 row/column/MOT | 398.26 / 40.33 / 433.23 | `evidence/benchmarks/task4_8_storage_times.csv` |
| Task 4.8 medians (ms) Q2 | 123.29 / 27.46 / 177.92 | same |
| Task 4.8 medians (ms) Q3 | 754.56 / 60.61 / 810.32 | same |
| Task 5 medians (ms): baseline / indexes / partitions / both | 2,854.93 / 2,948.49 / 3,157.26 / 2,896.43 | `evidence/benchmarks/task5_optimisation_times.csv` |
| Task 5 with `query_dop = 4`: indexed / partitioned+indexed | 404.27 / 287.08 (90 % faster than baseline) | `evidence/benchmarks/task5_dop_supplement.csv` |
| Task 6 corpus | 645 Wikipedia articles, 17,628 chunks, 384-d all-minilm, HNSW (L2) + BM25 indexes | `evidence/rag/rag_setup_summary.json`, `logs/task6_rag_indexes.out` |
| Task 6 metrics (100 held-out questions) | vector Recall@5 0.95 / MRR 0.8903 / NDCG@10 0.6658; BM25 0.93 / 0.8004 / 0.5544 | `evidence/rag/eval_metrics.json` |

## 5. Screenshots you must capture (real output, no edits)

Follow `evidence/evidence_register.csv`. Save PNG/JPG with the listed name into `evidence/selected/`.
Fast way: open Git Bash in the project folder, run `cat <log file>` (or the gsql command),
then take a screenshot with Windows `Win+Shift+S` and save it. For SQL proof that is not in a log,
run the command in the table. The two hand-made photos (S03, S04) and the signed contribution
statement (S31) must be real photos/scans from the group.

After the screenshots are in `evidence/selected/`, the report builder inserts them into the report
automatically if the file exists (otherwise a clear placeholder box is shown with the file name).

## 6. Before you submit

- [ ] All 31 evidence items captured (or explained in the report)
- [ ] Three student IDs filled on the cover and in `docs/GROUP_INFO.md`
- [ ] Reflections: 4 members × 150–200 words (write in your own words; the report has prompts)
- [ ] Contribution statement signed by all 4 members
- [ ] Report exported to PDF from Word (`report/final/`), TOC updated (right-click → Update Field)
- [ ] File name: `G2_TT1L_Assignment 1.pdf`, uploaded to eBwise before 27 Dec 2026, 11:59 p.m.
