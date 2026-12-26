#!/usr/bin/env bash
# Copy the source files into the container, where gsql can read them.
# Run scripts/cleaning/01_clean_items.py first.
set -e
export MSYS2_ARG_CONV_EXCL='*'
raw="data/raw/JD_IJCAI 19"
docker exec og7e mkdir -p /tmp/jd
docker exec -i og7e sh -c 'cat > /tmp/jd/user' < "$raw/user"
# Add the line number in front of every order line, and leave out the header.
awk 'NR > 1 {print NR "," $0}' "$raw/user_order" | docker exec -i og7e sh -c 'cat > /tmp/jd/user_order_numbered.csv'
docker exec -i og7e sh -c 'cat > /tmp/jd/items_clean.csv'  < data/cleaned/items_clean.csv
docker exec -i og7e sh -c 'cat > /tmp/jd/item_rejects.csv' < data/rejected/item_rejects.csv
docker exec -i og7e sh -c 'cat > /tmp/jd/item_fixes.csv'   < data/rejected/item_fixes.csv
docker exec og7e chmod -R a+rX /tmp/jd
docker exec og7e wc -l /tmp/jd/user /tmp/jd/user_order_numbered.csv /tmp/jd/item_rejects.csv /tmp/jd/item_fixes.csv
