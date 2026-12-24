# Individual Reflections Guide - Task 7.2

The report section 7.2 already contains the four drafts below (160-180 words each, within the
150-200 word requirement). **Every member must read their own draft, correct it, and confirm it
describes their real experience before submission.**

## Important - what to confirm

The project files do not record who did which part, because the work was not committed to Git
until 25 December 2026. The task split below follows the project plan and the report's
contribution table (Appendix A). Confirm or correct it:

| Member | Draft role (confirm) | Facts to check in your draft |
|---|---|---|
| HADI ABDULLA (242UC243PP) | Dataset profiling, cleaning, ETL loading, verification, report assembly | Did you check the basket rule (user + timestamp) and the 692 missing item_info rows? Did you notice the repeated table of contents and fix the report builder? |
| LEE XIN WEI (251UC2517T) | Dimensional model: grain, star schema, date dimension with China holidays, surrogate keys | Did you decide the grain sentence and keep `dim_category` as a snowflake of `dim_item`? Did you work on the 31 China holidays? |
| TEOH XING RU (263UC243Z9) | Task 4 SQL objects: procedure, trigger, function, complex query, ROLLUP, view, window functions; storage benchmark | Did you test the trigger (150-unit flag, 600-unit error, rollback) and the ROLLUP labels? Did you hit the MOT NUMERIC aggregate error and switch to DOUBLE PRECISION? |
| TOH SHI JUN (252UC254RW) | Task 5 optimisation and Task 6 vector/RAG evaluation | Did you run the index/partition tests and the `query_dop = 4` test? Did you find the openGauss crash with cosine HNSW and switch to L2? |

If a member did **different** work, change the reflection (and the contribution table in
Appendix A) to match the truth. Do not keep a claim that is not true for you.

## Editing a reflection in the report

1. Open `scripts/report/content_2.py`.
2. Find `REFLECTIONS = [` near the top part of the file. Each entry is
   `("NAME", "STUDENT ID", "text...")`.
3. Replace the text with your own final wording. Keep 150-200 words (the report prints the word
   count automatically).
4. Rebuild and export the PDF (see `docs/FINAL_SUBMISSION_CHECKLIST.md`).
5. Alternative: edit the paragraph directly in the final `.docx` with Word, then update the TOC
   (the docx layout is already final).

## Final drafts (also in the report, Section 7.2)

### Member 1: HADI ABDULLA (242UC243PP) - 174 words

I worked mainly on the data side of the project: I profiled the JD.com dataset, built the
cleaning script, loaded the warehouse and checked the final numbers. The hardest decision was the
basket. The source data has no order ID, so we had to decide whether one user at one timestamp is
a real basket. I checked the rows and we agreed to use user plus timestamp. That choice changes
every count in the fact table. Another difficult point was the 692 ordered items with no
item_info record. We kept those rows and mapped them to an Unknown item instead of deleting real
sales. If I did this work again without generative AI, I would write each cleaning rule myself
first and test it on a small sample before the full load. The AI also made a real mistake here:
it produced a PDF report with the table of contents printed twice because of a hidden template
control. I noticed it during page checking and we fixed the builder so the contents appears once.

### Member 2: LEE XIN WEI (251UC2517T) - 163 words

My main part was the dimensional model. I helped define the grain of the fact table, the five
dimensions, the surrogate keys and the date dimension with Chinese public holidays. The hardest
design decision was the grain sentence. One row per order is wrong because there is no order ID,
so we wrote one row per item bought by one user in one basket. I also had to decide whether
category should be its own dimension or a column in the item dimension. We kept dim_category as
a snowflake because category names repeat for thousands of items. Working on this taught me that
a date table needs real holiday rules, not just weekends. Without generative AI I would draw the
star schema by hand first and check each attribute against the source file before writing the
DDL. The AI's first star schema and ERD drawings were not proper database diagrams, so we rebuilt
them in draw.io with correct keys and crow's foot symbols.

### Member 3: TEOH XING RU (263UC243Z9) - 169 words

I worked mostly on Task 4, the SQL objects: the stored procedure, the trigger, the function, the
complex query, the ROLLUP query, the view and the window functions, and I helped run the row,
column and MOT timing tests. The hardest part was the trigger. I had to show the table before a
bad insert, after the log row was written and after a rejected row with quantity 600 was rolled
back, so the business rule was visible in the output. The ROLLUP query was also tricky because
the subtotal rows show NULL, and we used COALESCE to give them readable labels. I learned that
openGauss storage engines behave differently: MOT is fast for small lookups but not for large
joins, and it rejected our NUMERIC totals. That was a real AI mistake. The AI wrote NUMERIC
aggregate columns for the MOT table, the query failed, and we changed the copy to DOUBLE
PRECISION after testing. Without AI I would read the engine limits before writing the benchmark
DDL.

### Member 4: TOH SHI JUN (252UC254RW) - 174 words

I concentrated on Task 5 and Task 6. For Task 5 I ran the baseline, indexes only, partitions
only and both together, and checked the EXPLAIN ANALYZE plans. For Task 6 I helped load the
Natural Questions chunks, built the vector indexes and worked on the retrieval evaluation. The
hardest decision was the distance metric. We planned to use cosine distance, but the openGauss
build crashed when the HNSW index used cosine, so we switched to L2 after checking that the
all-minilm vectors have unit length, which makes the order of neighbours the same. Task 5 was
also hard because the indexes did not speed up the query until we understood that COUNT DISTINCT
sorting was the bottleneck; setting query_dop to 4 cut the time by about 90 percent. Without
generative AI I would run the benchmarks on one query at a time and record the plans myself. The
AI suggested the cosine index from the documentation without knowing it would crash, and we had
to find and correct that error through repeated tests.

## Assignment questions coverage

| Required point | Hadi | Lee | Teoh | Toh |
|---|---|---|---|---|
| 1. Task contributed most to | Data cleaning/ETL | Dimensional model | Task 4 SQL objects | Task 5 and 6 |
| 2. Hardest design decision | Basket definition | Grain sentence and snowflake | Trigger demonstration | Distance metric / index effect |
| 3. What to change without AI | Write rules first, test on sample | Draw schema by hand, check attributes | Read engine limits before DDL | Run benchmarks one by one, record plans |
| 4. Real AI error corrected | Duplicate table of contents in PDF | Poor ERD/star diagrams rebuilt in draw.io | NUMERIC aggregate failed on MOT | Cosine HNSW index crashed openGauss |

All four examples are real problems that occurred during this project.
