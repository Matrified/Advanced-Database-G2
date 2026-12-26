-- Task 4.3: how loyal are the buyers of an item?
-- KPI: share of buyers who bought the item again on another day.
CREATE OR REPLACE FUNCTION fn_repeat_buyer_level(p_item_key INT)
RETURNS VARCHAR AS $$
DECLARE
    v_buyers  INT;
    v_repeat  INT;
    v_rate    NUMERIC;
BEGIN
    SELECT COUNT(*), SUM(CASE WHEN days_bought > 1 THEN 1 ELSE 0 END)
      INTO v_buyers, v_repeat
      FROM (SELECT user_key, COUNT(DISTINCT date_key) AS days_bought
              FROM fact_order_line
             WHERE item_key = p_item_key
             GROUP BY user_key) b;

    IF v_buyers < 30 THEN
        RETURN 'Too few buyers';
    END IF;

    v_rate := 100.0 * v_repeat / v_buyers;
    RETURN CASE WHEN v_rate >= 15 THEN 'High'
                WHEN v_rate >= 8  THEN 'Medium'
                ELSE 'Low' END || ' (' || ROUND(v_rate, 1) || '%)';
END;
$$ LANGUAGE plpgsql;
