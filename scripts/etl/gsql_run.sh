#!/usr/bin/env bash
# Run a SQL file in the openGauss container (database cit6234) and save the output.
# Usage: scripts/etl/gsql_run.sh sql/file.sql logs/name.out
set -o pipefail
f="$1"
log="${2:-/dev/null}"
MSYS2_ARG_CONV_EXCL='*' docker exec -i og7e bash -c 'su - omm -c "gsql -d cit6234 -p 5432 -a -q"' < "$f" 2>&1 | tee "$log"
exit "${PIPESTATUS[0]}"
