#!/usr/bin/env bash
# Build the whole database from the raw files, in order.
# The tables must not exist yet.
set -e
cd "$(dirname "$0")/../.."
run() { echo "== $1"; scripts/etl/gsql_run.sh "$1" "logs/$2.out"; }
python scripts/cleaning/01_clean_items.py | tee logs/01_clean_items.out
scripts/etl/copy_files.sh
run sql/staging/01_staging_ddl.sql       staging_ddl
run sql/oltp/01_oltp_ddl.sql             oltp_ddl
run sql/dimensions/01_dimensions_ddl.sql dimensions_ddl
run sql/fact_tables/01_fact_ddl.sql      fact_ddl
run sql/etl/01_load_raw.sql              etl_01_load_raw
run sql/etl/02_clean_orders.sql          etl_02_clean_orders
run sql/etl/03_load_oltp.sql             etl_03_load_oltp
run sql/etl/04_load_dimensions.sql       etl_04_load_dimensions
run sql/etl/05_load_fact.sql             etl_05_load_fact
run sql/etl/06_verify.sql                etl_06_verify
