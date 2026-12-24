-- 02_run_fn_item_performance.sql
-- Use the KPI function on the 8 best-selling items (by units).
SELECT t.item_id, t.item_name, t.units_sold, t.order_lines,
       fn_item_performance(t.item_key) AS demand_label
FROM (
    SELECT i.item_key, i.item_id, i.item_name,
           SUM(f.quantity) AS units_sold, COUNT(*) AS order_lines
    FROM fact_order_line f
    JOIN dim_item i ON f.item_key = i.item_key
    WHERE i.item_key <> 0
    GROUP BY i.item_key, i.item_id, i.item_name
    ORDER BY units_sold DESC
    LIMIT 8
) t;
