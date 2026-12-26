-- The five best-selling cleaning and paper items, with their repeat-buyer level.
SELECT i.item_id, left(i.item_name, 20) AS item_name, t.units,
       fn_repeat_buyer_level(t.item_key) AS repeat_buyers
FROM (SELECT f.item_key, SUM(f.quantity) AS units
        FROM fact_order_line f
        JOIN dim_item     i ON i.item_key     = f.item_key
        JOIN dim_category c ON c.category_key = i.category_key
       WHERE c.cid1_name_en = 'Cleaning & Paper'
       GROUP BY f.item_key
       ORDER BY units DESC
       LIMIT 5) t
JOIN dim_item i ON i.item_key = t.item_key
ORDER BY t.units DESC;
