#!/usr/bin/env bash
# Run one SQL file in openGauss and save the output.
# Usage: scripts/etl/gsql_run.sh sql/etl/06_verify.sql logs/06_verify.out
set -o pipefail
MSYS2_ARG_CONV_EXCL='*' docker exec -i og7e \
  bash -c 'su - omm -c "gsql -d cit6234 -p 5432 -q -v ON_ERROR_STOP=1"' < "$1" 2>&1 | tee "${2:-/dev/null}"
exit "${PIPESTATUS[0]}"
