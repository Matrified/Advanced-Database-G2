-- 01_fn_item_performance.sql  (Task 4.3 User-defined function)
-- KPI: demand category of one item, based on the real units sold in fact_order_line.
-- Returns a label a manager can read (not a raw number).
CREATE OR REPLACE FUNCTION fn_item_performance(p_item_key INT)
RETURNS VARCHAR AS $$
DECLARE
    v_units BIGINT;
    v_lines BIGINT;
    v_revenue NUMERIC;
    v_label VARCHAR(30);
BEGIN
    SELECT COALESCE(SUM(quantity), 0), COUNT(*), COALESCE(SUM(gross_amount), 0)
      INTO v_units, v_lines, v_revenue
      FROM fact_order_line
     WHERE item_key = p_item_key;

    IF v_units >= 1000 THEN
        v_label := 'Best seller';
    ELSIF v_units >= 300 THEN
        v_label := 'Strong performer';
    ELSIF v_units >= 50 THEN
        v_label := 'Steady seller';
    ELSIF v_units > 0 THEN
        v_label := 'Low demand';
    ELSE
        v_label := 'No sales';
    END IF;
    RETURN v_label;
END;
$$ LANGUAGE plpgsql;

COMMENT ON FUNCTION fn_item_performance(INT) IS
'Returns the demand label of one item (Best seller / Strong performer / Steady seller / Low demand / No sales).';
