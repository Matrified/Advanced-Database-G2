#!/usr/bin/env bash
# Task 4.8, extra test: 8 sessions, each sells one unit 2,000 times (one transaction each).
# Usage: scripts/etl/write_test.sh row|mot|col [updates per session]
export MSYS2_ARG_CONV_EXCL='*'
docker exec -i og7e su - omm -c "bash -s $1 ${2:-2000}" <<'IN'
table=stock_$1; n=$2; dir=$(mktemp -d)
gsql -d cit6234 -p 5432 -q -c "UPDATE $table SET sold = 0"
for s in 1 2 3 4 5 6 7 8; do
  awk -v n="$n" -v s="$s" -v t="$table" 'BEGIN {srand(s); for (i = 0; i < n; i++)
    printf "UPDATE %s SET sold = sold + 1 WHERE item_key = %d;\n", t, 1 + int(rand() * 100)}' > "$dir/$s.sql"
done
start=$(date +%s.%N)
for s in 1 2 3 4 5 6 7 8; do gsql -d cit6234 -p 5432 -q -f "$dir/$s.sql" > "$dir/$s.log" 2>&1 & done
wait
end=$(date +%s.%N)
sold=$(gsql -d cit6234 -p 5432 -t -A -c "SELECT SUM(sold) FROM $table")
awk -v t="$table" -v a="$start" -v b="$end" -v sold="$sold" -v all="$((n * 8))" 'BEGIN {
  printf "%s: %d of %d updates saved in %.1f s = %.0f per second, %d refused\n", t, sold, all, b-a, sold/(b-a), all-sold}'
cat "$dir"/*.log | grep ERROR | sed 's/.*ERROR/ERROR/' | sort | uniq -c | head -3
rm -r "$dir"
IN
