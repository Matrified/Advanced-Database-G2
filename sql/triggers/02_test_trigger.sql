-- The test order is removed again by ROLLBACK, so the real data does not change.
BEGIN;
SELECT * FROM order_audit_log;                                   -- before: empty

INSERT INTO oltp_basket VALUES (0, '2019-02-18 23:59:59');
INSERT INTO oltp_basket_line VALUES (0, '2019-02-18 23:59:59', 4803330, 150);
SELECT * FROM order_audit_log;                                   -- after: one flagged order

INSERT INTO oltp_basket_line VALUES (0, '2019-02-18 23:59:59', 6743054, 600);   -- refused
ROLLBACK;
