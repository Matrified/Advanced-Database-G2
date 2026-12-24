-- 02_demo_trigger.sql
-- Demonstration of the trigger with controlled, rolled-back transactions.
-- No synthetic row is kept in the database: the test basket is rolled back at the end.
BEGIN;

-- BEFORE: count rows on the test basket timestamp (expect 0)
SELECT COUNT(*) AS before_rows FROM oltp_basket_line
WHERE basket_datetime = TIMESTAMP '2019-02-18 23:59:59';

INSERT INTO oltp_basket (user_id, basket_datetime)
VALUES (0, TIMESTAMP '2019-02-18 23:59:59');

-- Rule 1: quantity 150 (above 100) is allowed but flagged in the audit log
INSERT INTO oltp_basket_line (user_id, basket_datetime, item_id, quantity)
VALUES (0, TIMESTAMP '2019-02-18 23:59:59', 4803330, 150);

-- AFTER: the audit row written by the trigger
SELECT log_id, user_id, item_id, quantity, action, logged_at
FROM order_audit_log ORDER BY log_id DESC LIMIT 1;

SELECT COUNT(*) AS after_rows FROM oltp_basket_line
WHERE basket_datetime = TIMESTAMP '2019-02-18 23:59:59';

-- Rule 2: quantity 600 (above 500) must raise an error
SAVEPOINT sp_big_order;
INSERT INTO oltp_basket_line (user_id, basket_datetime, item_id, quantity)
VALUES (0, TIMESTAMP '2019-02-18 23:59:59', 6743054, 600);
ROLLBACK TO SAVEPOINT sp_big_order;

-- The rejected line is not in the table: still only the 150-unit line
SELECT COUNT(*) AS rows_after_blocked_insert FROM oltp_basket_line
WHERE basket_datetime = TIMESTAMP '2019-02-18 23:59:59';

-- Clean up the test data
ROLLBACK;

-- Nothing persisted from the test transaction
SELECT COUNT(*) AS rows_after_rollback FROM oltp_basket_line
WHERE basket_datetime = TIMESTAMP '2019-02-18 23:59:59';
