# Implementation log

The log of the earlier work is in `backup_2026-12-26/docs/IMPLEMENTATION_LOG.md`.

## Approvals

| Date | What | Status |
|---|---|---|
| 2026-12-26 | Dataset JD.com IJCAI 2019, and Natural Questions for Task 6 | Approved by Hadi |
| 2026-12-26 | Split the category table into three levels | Approved by Hadi |
| 2026-12-26 | Add 30 and 31 Dec 2018 as holidays | Approved by Hadi |
| | Add a row identifier to the fact table | Waiting |
| | Add a raw order table with labelled bad rows | Waiting |
| | Four fact tables for Task 5 (plain, indexes, partitions, both) | Waiting |
| | English names for the 41 top categories | Waiting |

## Step 0 — 2026-12-26

- Fact row count checked: 1,458,161.
- Schema, small tables and the RAG passages dumped to `backup_2026-12-26/db_dump/`. Restoring the dump was not tested.
- Snapshot commit `5c797bc`.
- 324 files moved to `backup_2026-12-26/`. All checksums match `MANIFEST_sha256.txt`. The four originals and `data/` were not touched.
- A check query on the vector table (`vector_norm`) crashed the database. It was started again and every row count matched. Do not use `vector_norm` on this build.
- `report_monthly_category` was refreshed for November 2018 by a test run of the procedure.
- 12 checked files brought back: dimension DDL, verification, procedure, trigger, function, grouping, view and the run script.
