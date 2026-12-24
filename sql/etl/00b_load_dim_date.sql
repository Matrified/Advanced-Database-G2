-- 00b_load_dim_date.sql
-- gsql meta-command: load dim_date from data/cleaned/dim_date.csv (calendar reference data,
-- China public holidays from the official State Council schedules for 2018 and 2019).
\copy dim_date from '/tmp/cit6234/dim_date.csv' with (format csv, header true)
SELECT COUNT(*) AS dim_date_rows, SUM(CASE WHEN is_holiday THEN 1 ELSE 0 END) AS holiday_rows FROM dim_date;
