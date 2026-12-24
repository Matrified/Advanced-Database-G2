# AGENTS.md — CIT6234 Advanced Database, Assignment 1 (Group G2 TT1L)

These rules apply to every agent or person who changes this project.

## 1. Read first

Read these files before you change anything:

1. `references/assignment_guidelines.pdf` — official task text.
2. `references/rubric.xlsx` — official mark allocation and penalties.
3. `docs/RUBRIC_TRACKER.md` — current status of each rubric criterion.
4. `docs/DATASET_RECOMMENDATION.md` — the approved dataset and schema.

## 2. Hard rules

- The dataset and the schema must have written approval in `docs/IMPLEMENTATION_LOG.md` before any database work starts.
- Do not edit the four original files in the project root. Work on the copies in `references/` and `report/working/`.
- Never overwrite the working report without a timestamped backup in `report/working/backup/`.
- Never invent numbers, timings, row counts, screenshots or group discussions. Every number in the report must come from a real command output saved in `evidence/` or `logs/`.
- Every SQL script must run on the installed openGauss version. Test it, then save it.
- SQL files live in `sql/<area>/`, Python scripts in `scripts/<area>/`. Use one naming style: `NN_topic.sql` or `nn_topic.py`.
- Keep credentials out of the repository. Use `sql/environment/env.example` for names only.
- Update `docs/RUBRIC_TRACKER.md` and `docs/IMPLEMENTATION_LOG.md` after each completed step.
- One task = one SQL script. Do not duplicate an existing implementation.
- Use the same fact grain and dimension keys in the ERD, the DDL, the ETL and the report.

## 3. Rubric facts to remember

- Total is 100 marks. The rubric sub-items add up to 100. The PDF task headings add up to 107. Use the rubric sub-items (see `docs/REFERENCE_AUDIT.md`).
- Automatic penalties exist for: no hand-drawn ERD photo, no handwritten grain worksheet, a query with `(0 rows)` and no explanation, no data quality issue, orphan fact rows with no explanation, missing screenshots, no `EXPLAIN ANALYZE` timing, identical reflections.

## 4. Environment

- Windows 11, Git Bash, Python 3.14, Docker Desktop (not always running), Ollama 0.40.3 (no models pulled yet).
- openGauss runs in Docker. Do not delete existing containers, volumes or databases.
- Deadline: 27 December 2026, 11:59 p.m. Use the time on rubric marks, not on decoration.
