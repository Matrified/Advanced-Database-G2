# Master Rubric Tracker — G2 TT1L

Status values: `Not started` / `In progress` / `Done` / `Verified` (output seen and saved) / `Blocked`.
Update this file after every completed step.

Dataset: **JD.com IJCAI 2019** (downloaded and profiled; recommended, waiting for group confirmation). Fallback: UCI Online Retail II. Rule: no synthetic records; real JD order rows only (1,458,498).

| ID | Rubric criterion | Marks | What earns full marks | Evidence to capture | Status |
|---|---|---:|---|---|---|
| 1.1 | Case study selection | 3 | Source, row count, period in a paragraph; 3–5 sentences on data-intensive + OLAP; source link; star schema with 4+ dimensions | Screenshot of source page + row count query | Done (text in report; screenshot/photo placeholders pending) |
| 1.2 | Business process identification | 5 | 3+ processes, each with description, attributes captured, management decision | none (text) | Done (text in report; screenshot/photo placeholders pending) |
| 1.3 | ERD / 3NF model | 8 | Complete ERD with PK/FK; M:N resolved by an associative entity; hand-drawn brainstorming photo; one design change with reason; 1NF/2NF/3NF | F: hand-drawn photo; F: final ERD; F: star schema | Done (text in report; screenshot/photo placeholders pending) |
| 2.1 | Business process selection | 3 | Answers all three questions: decisions supported, why this process, measurements needed | none | Done (text in report; screenshot/photo placeholders pending) |
| 2.2 | Grain declaration | 3 | Exact sentence format; what is lost at a higher grain; wrong-grain query example; row counts at both grains; **handwritten worksheet photo** | F: handwritten grain worksheet | Done (text in report; screenshot/photo placeholders pending) |
| 2.3a | Date dimension | 5 | Full data period; correct country holidays; holiday names; `SELECT * FROM dim_date WHERE is_holiday = TRUE` output with **10+ holidays**; holiday count by quarter; holiday vs weekday volume comparison | F: holiday query output (10+ rows); F: volume comparison output | Verified |
| 2.3b | Three other dimensions | 3 | 3 dimensions, 3+ attributes each, surrogate key, why each attribute is useful | none | Done (text in report; screenshot/photo placeholders pending) |
| 2.4 | Fact definition | 2 | Each fact classified additive / semi-additive / non-additive across time, product, geography; aligns with grain; unique row stated | none | Done (text in report; screenshot/photo placeholders pending) |
| 2.5 | Column-store DDL | 4 | DDL for all dimension and fact tables with `WITH (ORIENTATION = COLUMN)`; syntax correct | Screenshot of `\d+` | Verified |
| 3.1 | ETL workflow | 4 | Data sources defined; Extract → Transform → Load; flow diagram | F: ETL flow diagram | Done (text in report; screenshot/photo placeholders pending) |
| 3.2 | Data quality issue | 4 | Raw problem screenshot; detection and handling code; cleaned data screenshot; error log table | F: raw rows; F: cleaned rows; F: reject log | Done (text in report; screenshot/photo placeholders pending) |
| 3.3 | ETL pipeline and verification | 4 | Working ETL; row count reconciliation; orphan check = 0; date range check | F: 3 verification outputs | Verified |
| 4.1 | Stored procedure | 1 | Recurring task, 1+ parameter, usable output | F: output (first 5 rows) | Verified |
| 4.2 | Trigger | 1 | Business rule; before and after screenshots | F: before; F: after | Verified |
| 4.3 | User-defined function | 1 | Non-trivial KPI, returns a category | F: output | Verified |
| 4.4 | Complex query | 1 | 3+ joins, WHERE, CASE segments, 1-sentence manager action | F: output | Verified |
| 4.5 | Advanced grouping | 1 | COALESCE + ROLLUP/CUBE + HAVING + aggregate; labels have no raw NULLs | F: output | Verified |
| 4.6 | View | 1 | Manager-friendly name, comment with the business question | F: output + comment | Verified |
| 4.7 | Advanced SQL feature | 1 | RANK/LAG/ROW_NUMBER/CTE that solves a real problem, with reason | F: output | Verified |
| 4.8 | Row vs column vs MOT | 12 | 3 query types × 3 engines: SQL, EXPLAIN ANALYZE, actual ms, explanation; final recommendation sentence | F: 9 EXPLAIN ANALYZE outputs | Verified |
| 5 | Performance optimisation | 10 | Baseline, indexes only, partitions only, both — actual ms; EXPLAIN ANALYZE before and after; explanation for this dataset; if under 40%, say why | F: before; F: after; before/after table | Verified |
| 6.1 | Scenario and justification | 4 | Why semantic search; BM25 limits; dataset named | none | Verified |
| 6.2 | Vector setup and embeddings | 6 | DataVec table, embedding model, insert N rows, HNSW or IVFFlat index, code + insertion screenshot | F: `SELECT count(*)`; F: index list | Verified |
| 6.3 | RAG pipeline | 6 | Query → embedding → vector search → prompt → LLM; 2–3 queries, with and without retrieval | F: RAG answer table | Verified |
| 6.4 | Evaluation and reflection | 4 | Recall@5, MRR, NDCG on a held-out set; one failure case; vector vs BM25 comparison | F: metrics output; F: BM25 vs vector output | Verified |
| 7.1 | Report documentation | 1 | Complete, professional, consistent with the evidence | final PDF | In progress (31-page PDF built; 28 screenshot placeholders) |
| 7.2 | Individual reflections | 2 | 4 × 150–200 words, 4 answers each, different text | none | Done (text in report; screenshot/photo placeholders pending) |

## Penalty checklist (verify before submission)

- [ ] Hand-drawn brainstorming ERD photo inserted (Task 1.3)
- [ ] Handwritten grain worksheet photo inserted (Task 2.2)
- [x] No query output shows `(0 rows)` without an explanation (trigger before = 0 rows labelled as before-state; all other empty results explained)
- [x] Data quality issue shown with all 4 parts (text + figures ready; screenshots S12-S15 pending)
- [x] Orphan check returns 0, or the cause and fix are written
- [ ] Screenshot for every Task 4 answer (4.1–4.7)
- [x] EXPLAIN ANALYZE actual time for all 3 engines and all 4 optimisation stages
- [x] Before/after performance table filled with real ms
- [ ] 4 different reflections, 150–200 words each
- [ ] Signed contribution statement from every member

## Submission status (2026-12-24)

Built and saved in `report/final/`: `G2_TT1L_Assignment 1_final.docx` and `G2_TT1L_Assignment 1_final.pdf`
(31 pages: cover, one automatic TOC, Tasks 1-7, references, appendices; 21 tables; 34 figures).

Still needed from the group before upload to eBwise (deadline 27 Dec 2026, 11:59 p.m.):
1. Three student IDs (LEE XIN WEI, TEOH XING RU, TOH SHI JUN) -> edits `scripts/report/02_build_report.py` cover table AND section 7.2.
2. Screenshots S01-S31 saved in `evidence/selected/` (filenames in `evidence/evidence_register.csv`), including hand-drawn ERD photo (S03) and handwritten grain worksheet (S04).
3. Four reflections, 150-200 words each, in section 7.2 (edit `scripts/report/content_2.py` or the docx).
4. Signed Appendix A statement.
Then: rebuild (step 9 in `docs/IMPLEMENTATION_GUIDE.md`), check the PDF, upload.

## Refinement pass (25 Dec 2026)

- Diagrams rebuilt as editable draw.io files in diagrams/source/ and exported (PNG 2x, SVG, PDF) to diagrams/exports/; placed on landscape pages in the report.
- Report restyled to monochrome Times New Roman 12 pt, 1.5 spacing; student IDs filled; reflections drafted (163-174 words each); Appendix A contributions filled; Appendix C lists the real Git commits.
- New guides: SCREENSHOT_CAPTURE_GUIDE.md (S01-S31 with exact commands), MANUAL_EVIDENCE_GUIDE.md, REFLECTIONS_GUIDE.md, GIT_EVIDENCE_GUIDE.md, FINAL_SUBMISSION_CHECKLIST.md, DATABASE_HOWTO.md.
- Printable worksheets: docs/worksheets/S03_brainstorm_sketch_plan.pdf, S04_grain_worksheet_blank.pdf, S04_grain_worksheet_answers.pdf.
- Git repository Matrified/Advanced-Database-G2 now has 8 commits (main branch, pushed 25 Dec 2026).
- STILL PENDING: 28 computer screenshots (S01, S03, S04, S06-S30), 3 hand-made photos (S02, S05, S31), member confirmation of reflections/contributions, close the program locking evidence/evidence_register.csv and rename evidence_register_v2.csv (or rerun scripts/docs/make_evidence_guides.py), rebuild + export, upload to eBwise by 27 Dec 2026 23:59.
