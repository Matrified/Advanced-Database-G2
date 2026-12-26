# CIT6234 Assignment 1 — Group G2 TT1L

JD.com order data (IJCAI 2019) in openGauss 7.0.0-RC3, and a small question-answering demo on Natural Questions.

| Folder | What is in it |
|---|---|
| `sql/` | One script per task, grouped by area |
| `scripts/` | Python and shell scripts |
| `diagrams/` | draw.io files and their exports |
| `screenshots/` | Pictures taken by hand, with `CHECKLIST.md` |
| `handwritten/` | Photos of the sketch, grain worksheet and signatures |
| `report/` | Word report and PDF |
| `logs/` | Saved command output |
| `docs/` | Audit, log and list of AI corrections |
| `data/` | Raw and cleaned files, not in git |

Run a script: `scripts/etl/gsql_run.sh sql/etl/06_verify.sql logs/etl_06_verify.out`

Build everything from the raw files: `scripts/etl/build_all.sh`
