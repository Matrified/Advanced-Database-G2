# Rubric tracker

## Status now

Updated 26 December 2026. The audit below shows how the project stood before the rebuild.

| Line | Marks | Database and scripts | Diagram | Pictures and handwriting | Report text |
|---|---:|---|---|---|---|
| 1.1 | 3 | - | - | missing | to write |
| 1.2 | 5 | - | - | - | to write |
| 1.3 | 8 | done, three category tables | drawn, Hadi to review | sketch missing | to write |
| 2.1 | 3 | - | - | - | to write |
| 2.2 | 3 | done, order_line_no added | drawn, Hadi to review | worksheet missing | to write |
| 2.3 | 8 | done, 33 holidays | - | missing | to write |
| 2.4 | 2 | done | - | - | to write |
| DDL | 4 | done | - | missing | to write |
| 3.1 | 4 | done | drawn, Hadi to review | - | to write |
| 3.2 | 4 | done, 5 simulated bad rows | - | missing | to write |
| 3.3 | 4 | done, 0 orphans | - | missing | to write |
| 4.1 to 4.7 | 7 | done | - | missing | to write |
| 4.8 | 12 | done, timings saved | - | missing | to write |
| 5 | 10 | done, timings saved | - | missing | to write |
| 6.1 | 4 | - | drawn, Hadi to review | - | to write |
| 6.2 | 6 | done, 17,628 passages | - | missing | to write |
| 6.3 | 6 | done, three examples | - | missing | to write |
| 6.4 | 4 | done, 100 questions | - | missing | to write |
| 7.1 | 1 | - | - | - | to write |
| 7.2 | 2 | - | - | - | each member writes their own |

## Audit before the rebuild

Keep = the work is right and only needs a new screenshot. Fix = part of it is wrong. Redo = start that part again.
All old screenshots are retaken, because they were captured by a script. The whole report text is rewritten.

| Line | Marks | Verdict | What was found |
|---|---:|---|---|
| 1.1 Case study | 3 | Fix | Dataset, source and period are fine. The cited paper and its authors are wrong. |
| 1.2 Business processes | 5 | Fix | Three processes are needed, each with the data it captures and the decision it supports. Reword in plain sentences. |
| 1.3 ERD and 3NF | 8 | Redo | Category names break 3NF. The ERD must show three category levels. No hand-drawn sketch yet. |
| 2.1 Process selection | 3 | Fix | The choice is right. Answer the three questions directly. |
| 2.2 Grain | 3 | Redo | The four dimension keys do not identify a row. No handwritten worksheet yet. |
| 2.3 Dimensions and dates | 8 | Fix | 30 and 31 Dec 2018 are missing as holidays: 31 now, 33 correct. The query must be `SELECT *`. |
| 2.4 Facts | 2 | Fix | Unique row identification is asked for and is wrong now. |
| DDL column-store | 4 | Fix | All five dimensions and the fact are column-store. The fact needs a row identifier. |
| 3.1 Sources and ETL flow | 4 | Redo | The flow diagram has missing arrowheads and wrong labels. |
| 3.2 Data quality | 4 | Redo | The database holds only cleaned rows, so the raw problem cannot be shown. The fix log is cut short. |
| 3.3 Load and verify | 4 | Keep | Counts match (1,458,161), 0 orphans, date range is right. Rerun after the fact table changes. |
| 4.1 Procedure | 1 | Keep | Runs, returns 5 rows. |
| 4.2 Trigger | 1 | Keep | Flags one order, blocks another, then rolls back. |
| 4.3 Function | 1 | Fix | Runs, but the best sellers include a postage top-up item that is not a product. |
| 4.4 Complex query | 1 | Fix | Must be the same query, word for word, as Task 5. |
| 4.5 Grouping | 1 | Keep | Runs, 85 rows, labels are readable. |
| 4.6 View | 1 | Keep | Runs, the comment is present. |
| 4.7 Window function | 1 | Fix | Feb 2018 and Feb 2019 are part months, so their growth figures mislead. |
| 4.8 Row, column, MOT | 12 | Fix | Three scan queries exist. Nothing shows what MOT is good at. Rerun all timings. |
| 5 Optimisation | 10 | Redo | Under 40%. The fact table already has indexes, so "before" cannot be shown on it. |
| 6.1 Scenario | 4 | Fix | Content is usable, rewrite in plain words. |
| 6.2 Vector setup | 6 | Fix | 17,628 passages are loaded with an L2 index. Explain why L2. New screenshots. |
| 6.3 RAG pipeline | 6 | Fix | Not rerun yet. The diagram says top 5, the code uses 3. |
| 6.4 Evaluation | 4 | Fix | Old scores exist for 100 questions. Not rerun yet. |
| 7.1 Report | 1 | Redo | Placeholders, rubric talk and typed tables that imitate output. |
| 7.2 Reflections | 2 | Redo | AI drafts removed. Each member writes their own. |
| **Total** | **100** | | Keep 8, Fix 60, Redo 32 marks |

## Penalties to clear

| Penalty | Cost | What clears it |
|---|---|---|
| No hand-drawn ERD photo | 40% of Task 1.2 | The sketch |
| No handwritten grain worksheet | 40% of Task 2 | The worksheet |
| No simulated data quality issue | 30% of Task 3.2 | Raw table with bad rows |
| Missing reflection | 1 mark per member | Four reflections |
| Missing Task 4 screenshots | 30% of each task | New screenshots |
