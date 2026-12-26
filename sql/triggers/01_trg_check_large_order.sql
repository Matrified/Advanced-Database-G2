-- Task 4.2: more than 100 units of one item is written to an audit table,
-- more than 500 units is refused until a manager approves it.
CREATE TABLE order_audit_log (
    log_id     SERIAL PRIMARY KEY,
    user_id    INT,
    item_id    BIGINT,
    quantity   INT,
    action     VARCHAR(30),
    logged_at  TIMESTAMP(0) DEFAULT CURRENT_TIMESTAMP
);

CREATE OR REPLACE FUNCTION fn_check_large_order() RETURNS TRIGGER AS $$
BEGIN
    IF NEW.quantity > 500 THEN
        RAISE EXCEPTION '% units is above the 500 unit limit. Manager approval is needed.', NEW.quantity;
    ELSIF NEW.quantity > 100 THEN
        INSERT INTO order_audit_log (user_id, item_id, quantity, action)
        VALUES (NEW.user_id, NEW.item_id, NEW.quantity, 'FLAGGED_FOR_REVIEW');
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_check_large_order
BEFORE INSERT ON oltp_basket_line
FOR EACH ROW EXECUTE PROCEDURE fn_check_large_order();
