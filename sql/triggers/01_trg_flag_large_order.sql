-- 01_trg_flag_large_order.sql  (Task 4.2 Trigger)
-- Business rule a manager cares about:
--   * a single order line above 500 units must be blocked (needs manager approval)
--   * a single order line above 100 units is flagged in the audit table for review
-- The trigger sits on the row-store 3NF table oltp_basket_line (column-store tables
-- in openGauss do not support triggers).

DROP TRIGGER IF EXISTS trg_flag_large_order ON oltp_basket_line;
DROP TABLE IF EXISTS order_audit_log;
DROP FUNCTION IF EXISTS fn_flag_large_order();

CREATE TABLE order_audit_log (
    log_id     SERIAL PRIMARY KEY,
    user_id    INT,
    item_id    BIGINT,
    quantity   INT,
    action     VARCHAR(40),
    logged_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE OR REPLACE FUNCTION fn_flag_large_order() RETURNS TRIGGER AS $$
BEGIN
    IF NEW.quantity > 500 THEN
        RAISE EXCEPTION 'Order line quantity % is above the 500 unit limit. Manager approval is required.', NEW.quantity;
    END IF;
    IF NEW.quantity > 100 THEN
        INSERT INTO order_audit_log (user_id, item_id, quantity, action)
        VALUES (NEW.user_id, NEW.item_id, NEW.quantity, 'FLAGGED_FOR_REVIEW');
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_flag_large_order
BEFORE INSERT ON oltp_basket_line
FOR EACH ROW
EXECUTE PROCEDURE fn_flag_large_order();
