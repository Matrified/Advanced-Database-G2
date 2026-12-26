-- Task 4.8, extra test: many sessions change the same 100 stock rows at once.
CREATE TABLE stock_row (item_key INT NOT NULL PRIMARY KEY, sold INT NOT NULL) WITH (ORIENTATION = ROW);
CREATE TABLE stock_col (item_key INT NOT NULL PRIMARY KEY, sold INT NOT NULL) WITH (ORIENTATION = COLUMN);
CREATE FOREIGN TABLE stock_mot (item_key INT NOT NULL PRIMARY KEY, sold INT NOT NULL) SERVER mot_server;
INSERT INTO stock_row SELECT g, 0 FROM generate_series(1, 100) AS g;
INSERT INTO stock_col SELECT g, 0 FROM generate_series(1, 100) AS g;
INSERT INTO stock_mot SELECT g, 0 FROM generate_series(1, 100) AS g;
