"""Check referential integrity: ordered item_id vs item_info item_id.

Uses the cleaned staging files. Writes data/metadata/orphan_check.json.
Note: scripts/profiling/01_profile_jd.py reported 0 missing items because of a
bug in its search (it searched ordered ids inside the ordered-id array).
This script is the corrected check.
"""
import csv, json
from collections import Counter
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
order_items = set()
order_rows_by_item = Counter()
with open(ROOT / "data/cleaned/stg_order.csv", encoding="utf-8") as f:
    r = csv.reader(f); next(r)
    for row in r:
        order_items.add(row[1]); order_rows_by_item[row[1]] += 1
items = set()
with open(ROOT / "data/cleaned/stg_item.csv", encoding="utf-8") as f:
    r = csv.reader(f); next(r)
    for row in r:
        items.add(row[0])
missing = sorted(order_items - items)
rows_missing = sum(order_rows_by_item[i] for i in missing)
out = {
    "ordered_items": len(order_items),
    "items_in_item_info": len(items),
    "ordered_items_missing_from_item_info": len(missing),
    "order_rows_pointing_to_missing_items": rows_missing,
    "sample_missing_item_ids": missing[:10],
}
print(out)
json.dump(out, open(ROOT / "data/metadata/orphan_check.json", "w"), indent=2)
