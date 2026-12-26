# Where AI was wrong in this project

Real mistakes only. Each member can draw on these for the reflection, in their own words.

| # | What the AI work said or did | What is true | How it was found |
|---|---|---|---|
| 1 | The date table had 31 holidays | 33. The 2019 New Year holiday began on 30 Dec 2018 | Hadi reported it; checked against the official 2019 notice |
| 2 | One category table was in 3NF | Level 2 names depend on the level 2 id, and level 1 names on the level 1 id | Hadi reported it; checked with a query |
| 3 | The report cited the wrong paper and authors | "Semi-supervised User Profiling with Heterogeneous Graph Attention Networks", IJCAI 2019, pp. 2116–2122 | Hadi reported it; checked on ijcai.org |
| 4 | The four dimension keys identify a fact row | 6,472 key combinations are shared by 15,666 rows | Group-by query |
| 5 | Column-store was 10 to 12 times faster on all three queries | The second query was about 4.5 times faster | Recalculated from the old timing files |
| 6 | Timings were the median of 4 runs | The files hold 3 runs | Read the timing files |
| 7 | The indexes were B-tree | They are psort, the column-store index type | Read the live table definition |
| 8 | Growth of +265.8% and −63.2% in the first and last months | Those months are incomplete, so the figures mean nothing | Checked the first and last order dates |
| 9 | An AI check query was assumed safe | It crashed the database | Container stopped; restarted and recounted |
| 10 | The rebuilt load joined on `CAST(order_datetime AS DATE)` | In this openGauss mode the cast keeps the time of day, so only 93 of 1,458,161 rows were loaded | The row count check after loading |
| 11 | Indexes and partitions were expected to speed up the Task 4.4 query | The indexes are not used, and most of the time goes to one sort for COUNT(DISTINCT) | EXPLAIN ANALYZE |
| 12 | MOT was expected to be faster than row-store when many sessions write at once | On this laptop they are equal, and MOT refuses about 5% of the updates | Test with 8 sessions |
| 13 | The local AI model was expected to repeat its answer at temperature 0 | Asked five times who had the most money in 2018, it said Jeff Bezos three times and Bill Gates twice, from the same passages | Running the same question again |
