"""Clean the JD IJCAI 2019 raw files into staging CSV files.

Rules (all issues are real, measured in the raw data):
  user_order
    * datetime must be 'YYYY-MM-DD HH:MM:SS'
    * 'YYYY-MM-DD HH:MM:' (12,005 rows) is FIXED to ':SS' = 00 and logged
    * quantity <= 0 -> REJECT (none found)
    * dt column != date(datetime) -> FIXED: datetime wins, logged
    * same (user_id, item_id, datetime) twice -> keep first, REJECT the rest
  item_info (streamed line by line; 1.9 GB)
    * a line with broken quotes or not 11 fields -> REJECT (22 lines)
    * price empty or 'null' in an ordered item -> row KEPT, price NULL, logged
    * only items that appear in at least one order are written (538,290)
  user
    * gender must be 0 or 1, age_range not empty

Raw files are never modified. Outputs go to data/cleaned and data/rejected.
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "JD_IJCAI 19"
CLEAN = ROOT / "data" / "cleaned"
REJ = ROOT / "data" / "rejected"
META = ROOT / "data" / "metadata"
for d in (CLEAN, REJ, META):
    d.mkdir(parents=True, exist_ok=True)

csv.field_size_limit(sys.maxsize)

TS_OK = re.compile(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$")
TS_SHORT = re.compile(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:$")

summary = {"user_order": {}, "item_info": {}, "user": {}}

# ---------------------------------------------------------------- user
raw_u = RAW / "user"
csv.field_size_limit(sys.maxsize)
with open(raw_u, encoding="utf-8", newline="") as fi, \
     open(CLEAN / "stg_user.csv", "w", encoding="utf-8", newline="") as fo, \
     open(REJ / "reject_log.csv", "w", encoding="utf-8", newline="") as fr:
    r = csv.DictReader(fi)
    w = csv.writer(fo)
    rj = csv.writer(fr)
    rj.writerow(["source_file", "source_line", "record_key", "issue_code", "action", "raw_value"])
    w.writerow(["user_id", "gender", "age_range"])
    ok = bad = 0
    for ln, row in enumerate(r, start=2):
        uid = row["user_id"].strip()
        g = row["gender"].strip()
        a = row["age_range"].strip()
        if not uid.isdigit() or g not in ("0", "1") or not a:
            rj.writerow(["user", ln, uid, "INVALID_PROFILE_FIELD", "REJECTED", f"gender={g};age_range={a}"])
            bad += 1
            continue
        w.writerow([int(uid), int(g), a])
        ok += 1
summary["user"] = {"valid_rows": ok, "rejected": bad}

# ---------------------------------------------------------------- user_order
raw_o = RAW / "user_order"
seen = set()
fix_rows = []
seen_fix = set()
with open(raw_o, encoding="utf-8", newline="") as fi, \
     open(CLEAN / "stg_order.csv", "w", encoding="utf-8", newline="") as fo, \
     open(REJ / "reject_log.csv", "a", encoding="utf-8", newline="") as fr, \
     open(REJ / "fix_log.csv", "w", encoding="utf-8", newline="") as ff:
    fo.write("user_id,item_id,quantity,order_datetime,order_date,order_hour,src_line\n")
    rj = csv.writer(fr)
    fx = csv.writer(ff)
    fx.writerow(["source_file", "source_line", "record_key", "issue_code", "action", "raw_value"])
    ok = 0
    c = {"TRUNCATED_SECONDS_FIXED": 0, "DT_MISMATCH_FIXED": 0,
         "DUPLICATE_ORDER_ROW": 0, "INVALID_DATETIME": 0, "NON_POSITIVE_QUANTITY": 0,
         "BAD_FIELD_COUNT": 0}
    fi.readline()
    for ln, line in enumerate(fi, start=2):
        line = line.rstrip("\r\n")
        if not line:
            continue
        parts = line.split(",")
        if len(parts) != 5:
            rj.writerow(["user_order", ln, parts[0] if parts else "", "BAD_FIELD_COUNT", "REJECTED", line[:120]])
            c["BAD_FIELD_COUNT"] += 1
            continue
        uid, iid, qty, dt, d = (p.strip() for p in parts)
        if not (uid.isdigit() and iid.isdigit()):
            rj.writerow(["user_order", ln, uid, "INVALID_KEY", "REJECTED", line[:120]])
            c["BAD_FIELD_COUNT"] += 1
            continue
        if TS_SHORT.match(dt):
            dt = dt + "00"
            c["TRUNCATED_SECONDS_FIXED"] += 1
            if len(fix_rows) < 5000:
                fix_rows.append(["user_order", ln, f"{uid}|{iid}|{dt}", "TRUNCATED_SECONDS_FIXED",
                                 "FIXED_SECONDS_TO_00", parts[3]])
        elif not TS_OK.match(dt):
            rj.writerow(["user_order", ln, f"{uid}|{iid}", "INVALID_DATETIME", "REJECTED", dt])
            c["INVALID_DATETIME"] += 1
            continue
        try:
            q = int(qty)
        except ValueError:
            q = 0
        if q <= 0:
            rj.writerow(["user_order", ln, f"{uid}|{iid}|{dt}", "NON_POSITIVE_QUANTITY", "REJECTED", qty])
            c["NON_POSITIVE_QUANTITY"] += 1
            continue
        if dt[:10] != d:
            c["DT_MISMATCH_FIXED"] += 1
            if len(fix_rows) < 5000:
                fix_rows.append(["user_order", ln, f"{uid}|{iid}|{dt}", "DT_MISMATCH_FIXED",
                                 "USED_DATETIME_COLUMN", f"dt={d}"])
        key = (uid, iid, dt)
        if key in seen:
            rj.writerow(["user_order", ln, f"{uid}|{iid}|{dt}", "DUPLICATE_ORDER_ROW", "REJECTED", line[:120]])
            c["DUPLICATE_ORDER_ROW"] += 1
            continue
        seen.add(key)
        fo.write(f"{int(uid)},{int(iid)},{q},{dt},{dt[:10]},{dt[11:13]},{ln}\n")
        ok += 1
    for row in fix_rows:
        fx.writerow(row)
summary["user_order"] = {"valid_rows": ok, **c,
                         "fix_log_rows_written": len(fix_rows),
                         "distinct_ordered_items": None}
ordered_items = {int(k[1]) for k in seen}
del seen
summary["user_order"]["distinct_ordered_items"] = len(ordered_items)
print("user_order:", summary["user_order"])

# ---------------------------------------------------------------- item_info (line by line)
raw_i = RAW / "item_info"
kept = 0
stats = {"malformed_quote_REJECTED": 0, "missing_price_KEPT_NULL": 0, "items_scanned": 0,
         "ordered_items_kept": 0, "ordered_items_not_found": 0}
found = set()
with open(raw_i, encoding="utf-8", newline="") as fi, \
     open(CLEAN / "stg_item.csv", "w", encoding="utf-8", newline="") as fo, \
     open(REJ / "reject_log.csv", "a", encoding="utf-8", newline="") as fr, \
     open(REJ / "fix_log.csv", "a", encoding="utf-8", newline="") as ff:
    fo.write("item_id,cid1,cid2,cid3,cid1_name,cid2_name,cid3_name,brand_code,price,item_name,seg_name\n")
    wi = csv.writer(fo)
    rj = csv.writer(fr)
    fx = csv.writer(ff)
    fi.readline()
    for ln, line in enumerate(fi, start=2):
        stats["items_scanned"] += 1
        raw_line = line.rstrip("\r\n")
        if not raw_line:
            continue
        q = raw_line.count('"')
        if q % 2 == 1:
            rj.writerow(["item_info", ln, raw_line.split(",", 1)[0], "MALFORMED_QUOTE", "REJECTED", raw_line[:160]])
            stats["malformed_quote_REJECTED"] += 1
            continue
        if q == 0:
            parts = raw_line.split(",")
        else:
            try:
                parts = next(csv.reader([raw_line]))
            except Exception:
                parts = raw_line.split(",")
        if len(parts) != 11:
            rj.writerow(["item_info", ln, parts[0] if parts else "", "BAD_FIELD_COUNT", "REJECTED", raw_line[:160]])
            stats["malformed_quote_REJECTED"] += 1
            continue
        try:
            iid = int(parts[0])
        except ValueError:
            rj.writerow(["item_info", ln, parts[0], "INVALID_KEY", "REJECTED", raw_line[:160]])
            continue
        if iid not in ordered_items:
            continue
        found.add(iid)
        price = parts[8].strip()
        if price in ("", "null", "NULL"):
            price = ""
            stats["missing_price_KEPT_NULL"] += 1
            if stats["missing_price_KEPT_NULL"] <= 2000:
                fx.writerow(["item_info", ln, str(iid), "MISSING_PRICE", "KEPT_NULL_PRICE", "price=" + parts[8]])
        else:
            try:
                price = f"{float(price):.2f}"
            except ValueError:
                fx.writerow(["item_info", ln, str(iid), "INVALID_PRICE_TEXT", "KEPT_NULL_PRICE", "price=" + parts[8]])
                stats["missing_price_KEPT_NULL"] += 1
                price = ""
        clean = [p.replace('"', "'").replace("\n", " ").replace("\r", " ").strip()
                 for p in (parts[:8] + [price] + parts[9:11])]
        wi.writerow(clean)
        kept += 1
stats["ordered_items_kept"] = kept
stats["ordered_items_not_found"] = len(ordered_items) - len(found)
summary["item_info"] = stats
print("item_info:", stats)

with open(META / "clean_summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)
print("saved", META / "clean_summary.json")
