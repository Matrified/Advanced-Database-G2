# Reference Document Audit — CIT6234 Assignment 1

Audit date: 24 December 2026. Deadline: 27 December 2026, 11:59 p.m.
Files read: `CIT6234_Assignment 1_2630.pdf`, `CIT6234_Assignment 1_Rubircs.xlsx`, `aman assignment 1 old.pdf`, `G2_TT1L_Assignment 1.docx`.

---

## 1. Summary of the assignment

Build one data warehouse for a data-intensive OLTP system. Use openGauss for everything:
column-store tables for OLAP, MOT (memory-optimized tables) for row-store comparison, and the
openGauss vector engine (DataVec) for semantic search and RAG (retrieval-augmented generation).

| Item | Detail |
|---|---|
| Weight | 30% of the subject |
| Group size | 3–4 students |
| Submission | PDF soft copy through eBwise |
| Deadline | 27 Dec 2026, 11:59 p.m. |
| Late rule | −10% per day; not accepted after 3 days |
| Interview | You must run your own code on your own laptop and explain it, or you may fail |
| Contribution | Each member signs a contribution statement. Meeting logs or Git records are recommended |

The guidelines state clearly: marks are for evaluation, reasoning and explanation. Generic answers,
missing verification, and output that shows `(0 rows)` without an explanation lose marks.

### Task map and marks (rubric sub-items)

| Task | Sub-item | Marks |
|---|---|---:|
| 1 | 1.1 Case study selection | 3 |
| 1 | 1.2 Business process identification | 5 |
| 1 | 1.3 ERD / 3NF model, brainstorming photo, design change, 1NF/2NF/3NF | 8 |
| 2 | 2.1 Business process selection | 3 |
| 2 | 2.2 Grain declaration + handwritten worksheet | 3 |
| 2 | 2.3 Four dimensions; date dimension 5, other three 3 | 8 |
| 2 | 2.4 Fact definition | 2 |
| 2 | DDL for column-store tables | 4 |
| 3 | 3.1 Data sources and ETL workflow + flow diagram | 4 |
| 3 | 3.2 Data quality issue: raw, code, cleaned, error log | 4 |
| 3 | 3.3 ETL pipeline + three verification queries | 4 |
| 4 | 4.1 Stored procedure (1 parameter or more) | 1 |
| 4 | 4.2 Trigger with before/after screenshots | 1 |
| 4 | 4.3 User-defined function with a KPI category | 1 |
| 4 | 4.4 Complex query (3+ joins, WHERE, CASE) | 1 |
| 4 | 4.5 Grouping (COALESCE, ROLLUP/CUBE, HAVING, aggregate) | 1 |
| 4 | 4.6 View with a manager-friendly name and comment | 1 |
| 4 | 4.7 Advanced SQL feature | 1 |
| 4 | 4.8 Row vs column vs MOT comparison + final conclusion | 12 |
| 5 | 5.1 + 5.2 Indexing and partitioning, before/after table | 10 |
| 6 | 6.1 Scenario and justification | 4 |
| 6 | 6.2 Vector setup, insertion screenshot, code | 6 |
| 6 | 6.3 RAG pipeline and with/without comparison | 6 |
| 6 | 6.4 Metrics, failure case, BM25 comparison | 4 |
| 7 | 7.1 Report documentation | 1 |
| 7 | 7.2 Individual reflections, 150–200 words each | 2 |
| | **Total** | **100** |

### Penalties in the rubric (these decide pass or fail more than the marks do)

| Trigger | Penalty |
|---|---|
| No hand-drawn brainstorming ERD photo | −40% of Task 1.3 |
| No handwritten grain worksheet | −40% of Task 2 |
| A query returns `(0 rows)` with no explanation | −40% of that task |
| No simulated data quality issue | −30% of Task 3.2 |
| Orphan rows in the fact table with no explanation | −30% of Task 3 |
| Missing verification query | −5% each |
| Missing screenshot for a Task 4 answer | −30% of that sub-task |
| No `EXPLAIN ANALYZE` timing | 0 for Task 5 |
| No before/after performance table | −40% of Task 5 |
| Identical reflections | 0 for the reflection marks |
| Missing reflection | −1 mark per member |

---

## 2. Discrepancies between the PDF and the Excel rubric

| # | PDF says | Rubric says | Decision |
|---|---|---|---|
| 1 | Task 2 heading = 21 marks; sub-items 3 + 3 + 8 + 2 + 4 = 20 | Sub-items as listed = 20 | Follow the sub-items. Do the work for all sub-items. |
| 2 | Task 4 heading = 25 marks; 4.1–4.7 = 7 marks, 4.8 = 12, "Final conclusion" = 3 | Task 4 sub-items sum to 19 | Follow the rubric sub-items and always write the final conclusion. Total stays 100. |
| 3 | PDF task headings total 107 | Rubric total = 100 | Treat 100 as the real total. |
| 4 | Rubric penalty row: "No hand-drawn brainstorming ERD photo" = −40% of "Task 1.2" | The column "Applicable Task" says 1.3, the guideline puts it in 1.3 | It applies to Task 1.3. |
| 5 | Rubric: "Identical reflections = 0 for Task 6.2" | Task 6.2 is the vector setup; reflections are Task 7.2 | It means Task 7.2. |
| 6 | PDF 2.3: show the holiday query output | Rubric: the screenshot must show **10 or more holidays** | The chosen dataset must produce at least 10 holiday rows. This is a dataset selection rule. |
| 7 | PDF 3.2: "simulate a data quality issue" | Rubric: "no simulated issue" is a penalty | A real issue from the data is acceptable, but document it as the required issue with raw, code, cleaned and log evidence. |
| 8 | PDF does not fix the number of MOT query types | Rubric: 3 query types for each of row, column, MOT | Do 3 query types × 3 engines. |

---

## 3. Review of the draft report `G2_TT1L_Assignment 1.docx`

### What exists now

- Cover page: FCI, Multimedia University, Cyberjaya, CIT6234, Trimester 2630, Tutorial Section TT1L, Dr. Neoh Hoo Thye, "Group 2".
- Member table: **one** member filled in: HADI ABDULLA, 242UC243PP. Three rows are blank.
- A draft table of contents (typed text, not a field).
- The full section skeleton for Tasks 1–7 and Appendices, written as prompts to the group.
- The rubric table copied into the document (29 rows) and the penalty table (15 rows).
- One placeholder table for the three extra dimensions, one for facts, one for the Task 5 before/after times.
- Reflection heading for "Member 1 (Hadi Abdulla)"; Members 2–4 are blank.
- A lock file `~$_TT1L_Assignment 1.docx` exists, so the file is open in Word.

### Problems found

| Issue | Effect | Fix |
|---|---|---|
| All headings use the `Normal` style. No Word heading styles. | Word cannot build an automatic table of contents. | Rebuild the report with Heading 1/2/3 styles. |
| No dataset chosen. Every content line is a placeholder or a prompt. | Task 1.1 (3) and every later task are at 0. | Choose the dataset (see `DATASET_RECOMMENDATION.md`). |
| Junk text: "Start here--------", "task 1…", "dafdafadf task1.1", "asdfad". | Unprofessional. | Delete in the working copy. |
| The rubric and penalty tables were pasted into the report. | Adds ~3 pages of marking scheme. | Delete. Keep them in `docs/RUBRIC_TRACKER.md`. |
| Only 1 of 4 members is listed. | Cover page is incomplete. | Fill in names and IDs from the group. |
| No figures, no screenshots, no SQL. | All evidence tasks are open. | Follow `docs/RUBRIC_TRACKER.md`. |
| The typed table of contents has "[Page]" placeholders. | Looks unfinished. | Use a real Word TOC field. |

### What can be kept

- The cover page design and the header details.
- The section order and numbering (it follows the PDF well).
- The three placeholder tables (dimensions, facts, before/after times) — keep the structure, replace the text.

---

## 4. Review of the senior report (`aman assignment 1 old.pdf`)

### Good points to copy as a format reference

- Cover page with a member table, tutorial group and lecturer name.
- Numbered structure `1.0 Task 1 … 4.7 Window Functions`.
- Dataset description, then justification, then source — in that order.
- Business processes split into Description / Data Captured / Business Significance.
- A clear design-change paragraph (branch attributes moved out of INSTITUTION).
- 1NF / 2NF / 3NF justified with real column names.
- Fact table with additivity per dimension.
- A before/after table with plan types (Seq Scan, Index Scan, Partition Pruning).

### Technical weak points — do not repeat these

| Weak point | Why it matters |
|---|---|
| **No MOT comparison at all** in 4.8. Only row-store vs column-store. | The current rubric gives 12 marks for the three-engine comparison. The senior report is from an older version of the assignment. |
| **No Task 6 vector database or RAG** section. | 20 marks. The senior report cannot be a reference for Task 6. |
| Task 6 is only "Documentation and Reflections". | Same reason. |
| Holiday list error: Independence Day (4 July) is listed in Q2 and Labor Day in Q3, but the Q2 count says 2 and Q4 says 4 with a wrong mix. | A lecturer will notice a wrong calendar. Build the date dimension from an official holiday list. |
| The dim_date attribute list in 2.3 is misaligned (data types sit on the wrong names). | Readability and correctness. Use a table. |
| Task 5 "both" stage (4.34 ms) is slower than "indexes only" (3.21 ms) and this is not discussed. | The rubric asks you to explain the result. An unexplained slower stage loses marks. |
| Times are 3–8 ms on a claimed 1.2M-row table, and the improvement is under 40% with no explanation. | The rubric says: if improvement is under 40%, explain why. |
| Reflections are photos on separate pages, and the text was not visible. | Use typed text with a word count. |
| No ETL code or screenshots visible in the text. | Task 3 needs raw / cleaned / log screenshots. |

**Conclusion:** use the senior report only for layout and section wording. Do not use its numbers, its
schema, its FDIC dataset or its SQL.

---

## 5. Completed, missing and to improve

### Completed
- Cover page shell and member table (1 of 4 members).
- Section skeleton and numbering for all tasks.
- Copies of all four references saved in `references/`.
- Project folder structure and working report copy.

### Missing (all must be produced)
- Dataset choice and download.
- openGauss container with DataVec and MOT verified.
- Task 1: dataset facts, 3 processes, hand-drawn brainstorming photo, 3NF ERD, star schema, design change, 1NF/2NF/3NF text.
- Task 2: grain worksheet photo, dim_date with UK holidays, 3 more dimensions, facts, column-store DDL.
- Task 3: ETL scripts, flow diagram, one data quality issue with 4 pieces of evidence, 3 verification queries.
- Task 4: 7 SQL objects + 3 × 3 engine comparison with EXPLAIN ANALYZE.
- Task 5: index and partition DDL, 4 timing stages.
- Task 6: RAG corpus, embeddings, DataVec table and HNSW index, RAG script, metrics, failure case, BM25 comparison.
- Task 7: reflections (4 × 150–200 words), contribution statements.
- Report rebuild with Heading styles, automatic TOC, figures and captions.
- All screenshots (see `docs/RUBRIC_TRACKER.md` column "Evidence").

### Needs improvement in our draft
- Change heading styles. Remove the pasted rubric. Fill in members. Make the cover page professional.

---

## 6. Priority order (marks × dependency × time)

| Order | Work | Marks at risk | Why this order |
|---:|---|---:|---|
| 1 | Dataset decision and download; openGauss 7.0.0 container | blocks all | Nothing can be built before this. |
| 2 | Task 2.3 date dimension with UK holidays (10+ rows) | 8 + penalty | High marks, high penalty, easy to get wrong. |
| 3 | Task 1 ERD + star schema + brainstorming photo | 8 + penalty | Needed by Tasks 2–5. |
| 4 | Task 2 grain + dimensions + facts + DDL | 13 | Feeds ETL and SQL. |
| 5 | Task 3 ETL with one data quality issue | 12 | Feeds all measurements. |
| 6 | Task 4.8 row vs column vs MOT | 12 | Biggest single item; needs 3 copies of the fact table. |
| 7 | Task 5 indexes and partitions | 10 | Uses the Task 4.4 query. |
| 8 | Task 6 vector and RAG | 20 | Big, but self-contained. Needs Ollama or an API key. |
| 9 | Task 4.1–4.7 | 7 | Fast to write after the tables exist. |
| 10 | Report assembly, screenshots, reflections | 3 + presentation | Do it from day 2 in parallel, not at the end. |

### Time check

Today is 24 December. The deadline is 27 December, 11:59 p.m. That is about **3 days**.
The plan must finish Task 6 (20 marks) before the report polish. Screenshot collection should run in
parallel with the implementation, because evidence cannot be recreated later without the database.
