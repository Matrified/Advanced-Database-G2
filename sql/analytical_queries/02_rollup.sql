-- Task 4.5: 2018 revenue by category and price band, with subtotals and a grand total.
SELECT COALESCE(c.cid1_name_en, 'All categories') AS category,
       COALESCE(i.price_band, 'All prices')       AS price_band,
       COUNT(*)                                   AS order_lines,
       SUM(f.quantity)                            AS units,
       ROUND(SUM(f.gross_amount), 0)              AS revenue_yuan
FROM fact_order_line f
JOIN dim_date     d ON d.date_key     = f.date_key
JOIN dim_item     i ON i.item_key     = f.item_key
JOIN dim_category c ON c.category_key = i.category_key
WHERE d.year = 2018
  AND i.price_band <> 'Unknown'
GROUP BY ROLLUP (c.cid1_name_en, i.price_band)
HAVING SUM(f.quantity) >= 5000
ORDER BY revenue_yuan DESC;
