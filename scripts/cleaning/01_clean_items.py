"""Clean the raw item file and keep only the items that were ordered.

item_info is 1.9 GB (6.9 million items), so it is read line by line here instead of
being loaded into openGauss. Orders and users are small enough to be cleaned in SQL
(sql/etl/02_clean_orders.sql).

Rules
  * a line with an unclosed quote, or without 11 fields, is rejected and logged
  * an ordered item with no price is kept with an empty price and logged
  * brand codes such as 12002.0 become 12002

Output
  data/cleaned/items_clean.csv
  data/rejected/item_rejects.csv
  data/rejected/item_fixes.csv
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "JD_IJCAI 19"
LOG_HEADER = ["source_file", "source_line", "record_key", "issue_code", "action", "raw_value"]

with open(RAW / "user_order", encoding="utf-8") as f:
    next(f)
    ordered = {line.split(",")[1] for line in f}
print("ordered items:", len(ordered))

read = kept = rejected = no_price = 0
with open(RAW / "item_info", encoding="utf-8", newline="") as src, \
     open(ROOT / "data/cleaned/items_clean.csv", "w", encoding="utf-8", newline="") as f_ok, \
     open(ROOT / "data/rejected/item_rejects.csv", "w", encoding="utf-8", newline="") as f_bad, \
     open(ROOT / "data/rejected/item_fixes.csv", "w", encoding="utf-8", newline="") as f_fix:
    ok, bad, fix = csv.writer(f_ok), csv.writer(f_bad), csv.writer(f_fix)
    ok.writerow(next(src).strip().split(","))
    bad.writerow(LOG_HEADER)
    fix.writerow(LOG_HEADER)

    for line_no, line in enumerate(src, start=2):
        read += 1
        line = line.rstrip("\r\n")
        item_id = line.split(",", 1)[0]

        if line.count('"') % 2 == 1:
            bad.writerow(["item_info", line_no, item_id, "UNCLOSED_QUOTE", "REJECTED", line[:160]])
            rejected += 1
            continue
        fields = next(csv.reader([line])) if '"' in line else line.split(",")
        if len(fields) != 11:
            bad.writerow(["item_info", line_no, item_id, "WRONG_FIELD_COUNT", "REJECTED", line[:160]])
            rejected += 1
            continue
        if item_id not in ordered:
            continue

        fields = [x.strip() for x in fields]
        fields[7] = fields[7].removesuffix(".0")
        if fields[8] in ("", "null", "NULL"):
            fix.writerow(["item_info", line_no, item_id, "MISSING_PRICE", "KEPT_WITHOUT_PRICE", fields[8]])
            fields[8] = ""
            no_price += 1
        ok.writerow(fields)
        kept += 1

print("items read:", read)
print("items kept:", kept)
print("lines rejected:", rejected)
print("kept without price:", no_price)
