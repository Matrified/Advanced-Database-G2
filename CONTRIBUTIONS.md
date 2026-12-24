# Contributions - CIT6234 Assignment 1 (Group G2 TT1L)

Repository: https://github.com/Matrified/Advanced-Database-G2

This file records the work for the project. It is filled from the project plan and the report's
contribution table (Appendix A). **Each member must confirm their row.** Update the table if a
member did different work. Commit only real changes.

| Member | Student ID | Actual task | Evidence | Git contribution | Verification |
|---|---|---|---|---|---|
| HADI ABDULLA | 242UC243PP | Project coordination; dataset profiling; cleaning rules and ETL loading; warehouse verification; report assembly | `scripts/cleaning/`, `scripts/etl/`, `sql/etl/`, `logs/etl_verify.out`, `logs/task2_date_dimension.out`, `report/final/`, `diagrams/` | Owner of `Matrified/Advanced-Database-G2`; commits `Initial commit` through `Final report` on 25 Dec 2026 (see Appendix C) | Confirm by member |
| LEE XIN WEI | 251UC2517T | Dimensional model: grain, star schema, surrogate keys, `dim_category` snowflake; date dimension with 31 China public holidays; grain worksheet | `sql/dimensions/`, `sql/fact_tables/`, `scripts/cleaning/02_build_dim_date.py`, `docs/worksheets/S04_grain_worksheet_*.pdf` | To add: commit own corrections / review from own account | Pending member confirmation |
| TEOH XING RU | 263UC243Z9 | Task 4 SQL objects: stored procedure, trigger, function, complex query, ROLLUP, view, window functions; row/column/MOT benchmark | `sql/procedures/`, `sql/triggers/`, `sql/functions/`, `sql/analytical_queries/`, `sql/storage_benchmarks/`, `scripts/etl/04_bench_storage.py`, `evidence/benchmarks/task4_8_storage_times.csv` | To add: commit own corrections / review from own account | Pending member confirmation |
| TOH SHI JUN | 252UC254RW | Task 5 optimisation benchmark (indexes, partitions, query_dop); Task 6 vector/RAG pipeline and retrieval evaluation | `sql/optimisation/`, `scripts/etl/05_bench_task5.py`, `06_bench_task5_dop.py`, `scripts/rag/`, `sql/vector_rag/`, `evidence/rag/`, `logs/task6_*` | To add: commit own corrections / review from own account | Pending member confirmation |

## Notes

- The implementation, SQL, scripts, diagrams and report were produced with generative-AI
  assistance during this project. The declarations and reflections in the report state which AI
  errors were found and corrected. Members must ensure the assignment's AI-use rules are followed.
- Git history starts on 25 December 2026 because the repository was empty before then. No earlier
  commits were created or backdated.
- Hand-drawn ERD (S02), handwritten grain worksheet (S05) and signed statement (S31) are physical
  group evidence and are not stored in this repository until the group adds the photos.
