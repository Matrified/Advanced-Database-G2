-- Task 2.2: category revenue in November 2018 at our grain, and when each basket counts fully
-- under the category with its largest amount.
WITH line AS (
  SELECT f.user_key, s.order_datetime, c.cid1_name_en AS category, f.gross_amount
  FROM fact_order_line f
  JOIN stg_order s    ON s.order_line_no = f.order_line_no
  JOIN dim_item i     ON i.item_key = f.item_key
  JOIN dim_category c ON c.category_key = i.category_key
  WHERE f.year_month = 201811
), cat AS (
  SELECT user_key, order_datetime, category, SUM(gross_amount) AS amount
  FROM line GROUP BY 1, 2, 3
), basket AS (
  SELECT category,
         SUM(amount) OVER (PARTITION BY user_key, order_datetime) AS total,
         ROW_NUMBER() OVER (PARTITION BY user_key, order_datetime ORDER BY amount DESC NULLS LAST, category) AS n
  FROM cat
)
SELECT a.category, a.right_yuan, b.wrong_yuan, ROUND(100*(b.wrong_yuan-a.right_yuan)/a.right_yuan,1) AS pct
FROM (SELECT category, ROUND(SUM(gross_amount),0) right_yuan FROM line GROUP BY 1) a
JOIN (SELECT category, ROUND(SUM(total),0) wrong_yuan FROM basket WHERE n=1 GROUP BY 1) b ON a.category=b.category
ORDER BY a.right_yuan DESC LIMIT 16;
