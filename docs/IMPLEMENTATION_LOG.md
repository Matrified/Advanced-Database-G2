# Implementation log

The log of the earlier work is in `backup_2026-12-26/docs/IMPLEMENTATION_LOG.md`.

## Approvals

| Date | What | Status |
|---|---|---|
| 2026-12-26 | Dataset JD.com IJCAI 2019, and Natural Questions for Task 6 | Approved by Hadi |
| 2026-12-26 | Split the category table into three levels | Approved by Hadi |
| 2026-12-26 | Add 30 and 31 Dec 2018 as holidays | Approved by Hadi |
| 2026-12-26 | Add a row identifier to the fact table | Approved by Hadi |
| 2026-12-26 | Add a raw order table with labelled bad rows | Approved by Hadi |
| 2026-12-26 | Four fact tables for Task 5 (plain, indexes, partitions, both) | Approved by Hadi |
| 2026-12-26 | New folder paths in AGENTS.md | Approved by Hadi |
| 2026-12-26 | English names for the 41 top categories | Approved by Hadi |

## Step 0 — 2026-12-26

- Fact row count checked: 1,458,161.
- Schema, small tables and the RAG passages dumped to `backup_2026-12-26/db_dump/`. Restoring the dump was not tested.
- Snapshot commit `5c797bc`.
- 324 files moved to `backup_2026-12-26/`. All checksums match `MANIFEST_sha256.txt`. The four originals and `data/` were not touched.
- A check query on the vector table (`vector_norm`) crashed the database. It was started again and every row count matched. Do not use `vector_norm` on this build.
- `report_monthly_category` was refreshed for November 2018 by a test run of the procedure.
- 12 checked files brought back: dimension DDL, verification, procedure, trigger, function, grouping, view and the run script.

## Database rebuild — 2026-12-26

- Neither fix zip was in Downloads, so the SQL was written again. DBeaver 25.0.2 was already in `C:\bin\dbeaver`, so nothing was installed.
- The old tables were moved to schema `old_version` (four were renamed with `old_`). `sql/undo/02_undo.sql` puts them back; it was run once and worked.
- New load: 1,458,503 raw rows (5 simulated) minus 342 rejected = 1,458,161 fact rows. 0 orphans.
- Compared with the old tables: same order rows, same totals (2,236,451 units, 329,628,822.65 yuan), only 30 and 31 Dec 2018 changed in the calendar.
- `seg_name` was left out of `oltp_item`. It is a list of words in one column, which breaks 1NF, and it only repeats the item name.
- `gender_desc` became `gender_code`, because the source does not say what 0 and 1 mean.
- The user-defined function now measures repeat buyers instead of units sold.
- The database time zone was set to Asia/Kuala_Lumpur, so screenshots show the local time.
- Task 4.8 and Task 5 timed again: `logs/times_storage.csv`, `logs/times_task5.csv`.

## Diagrams and Task 6 — 2026-12-26

- draw.io 33.0.9 installed with winget. Four diagrams drawn in `diagrams/`, exported with `scripts/export_diagrams.sh`.
- 17,628 passages embedded and loaded again. Every embedding has length 1.0000, so L2 and cosine give the same order.
- 100 questions scored again, with the same result as before: `logs/rag_evaluation.out`.
- The Task 6 scripts now run SQL through the container, so they need no password.
- Timings are about three times slower while the AI model is in memory. Take timing screenshots with the model unloaded.
- Task 5 extra timings saved in `logs/times_task5_extra.csv`: the rewritten query takes 228.3 ms on the plain table and 203.1 ms on the partitioned one. The original query with 256 MB of sort memory takes 518.8 ms.

## Report — 2026-12-26

- Report text written for Tasks 1 to 6. `scripts/report/01_build_report.py` builds the Word file and backs up the old one; `02_make_pdf.ps1` makes the PDF.
- Missing pictures and the numbers read from them are marked in yellow.
- Extra facts used in the report are in `logs/report_facts.out`.
- Pictures were numbered again in the order they are taken. The write test is a table, not a picture, because it is run by a script.
- `scripts/rag/01_fetch_nq_corpus.py` brought back; it sends no project details to the websites.

## Final report check - 2026-12-27

- Handwritten sketch and grain worksheet, Hadi's reflection and Hadi's contribution line added. Signature boxes are empty.
- The Executed lines in Task 4 show the date and time from the DBeaver status line.
- Pictures 09 and 26 retaken by Hadi and checked.
- Appendix added: a blank meeting record and the real commit history, read from Git when the report is built.
- Final audit: numbers checked again in the database, the wrong-grain example measured (`logs/wrong_grain.out`), dim_date attributes and the Task 6 helper code added. The one report is `report/G2_TT1L_Assignment1_FINAL`.
