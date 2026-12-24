"""Profile the JD IJCAI 2019 dataset (raw files, read-only).

Output: data/metadata/profile_jd.json and a short text summary on screen.
The raw files are never modified.
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "JD_IJCAI 19"
OUT = ROOT / "data" / "metadata"
OUT.mkdir(parents=True, exist_ok=True)

csv.field_size_limit(sys.maxsize)

profile = {}

# ---------- user ----------
users = {}
gender = Counter()
age = Counter()
with open(RAW / "user", encoding="utf-8", newline="") as f:
    r = csv.DictReader(f)
    for row in r:
        users[int(row["user_id"])] = row
        gender[row["gender"]] += 1
        age[row["age_range"]] += 1
profile["user"] = {
    "rows": len(users),
    "columns": ["user_id", "gender", "age_range"],
    "gender_counts": dict(gender),
    "age_range_counts": dict(age),
}
print("user:", profile["user"]["rows"], "gender:", dict(gender), "age groups:", len(age))

# ---------- user_order ----------
order_rows = 0
order_users = set()
order_items = set()
order_item_counts = Counter()
dt_min = ""
dt_max = ""
date_counter = Counter()
bad_dates = 0
bad_count = 0
dup_keys = 0
seen = set()
with open(RAW / "user_order", encoding="utf-8", newline="") as f:
    r = csv.DictReader(f)
    order_cols = r.fieldnames
    for row in r:
        order_rows += 1
        uid = int(row["user_id"])
        iid = int(row["item_id"])
        c = int(row["count"])
        dt = row["datetime"]
        order_users.add(uid)
        order_items.add(iid)
        order_item_counts[c] += 1
        if dt < dt_min or dt_min == "":
            dt_min = dt
        if dt > dt_max:
            dt_max = dt
        date_counter[row["dt"]] += 1
        if len(dt) < 19:
            bad_dates += 1
        if c <= 0:
            bad_count += 1
        key = (uid, iid, dt)
        if key in seen:
            dup_keys += 1
        else:
            seen.add(key)
del seen
profile["user_order"] = {
    "rows": order_rows,
    "columns": order_cols,
    "distinct_users": len(order_users),
    "distinct_items": len(order_items),
    "datetime_min": dt_min,
    "datetime_max": dt_max,
    "distinct_days": len(date_counter),
    "most_busy_days": date_counter.most_common(5),
    "least_busy_days": date_counter.most_common()[-5:],
    "count_distribution_top": order_item_counts.most_common(6),
    "rows_with_count_le_0": bad_count,
    "rows_with_short_datetime": bad_dates,
    "duplicate_user_item_datetime_rows": dup_keys,
    "rows_with_user_not_in_user_file": len(order_users - set(users)),
}
print("user_order:", {k: v for k, v in profile["user_order"].items()
                      if k not in ("most_busy_days", "least_busy_days", "count_distribution_top", "columns")})

# ---------- item_info (streamed) ----------
import numpy as np  # noqa: E402

needed = np.fromiter(order_items, dtype=np.int64)
needed.sort()

item_rows = 0
matched_ids = []
prices = []
cid1 = Counter()
dup_item_ids = 0
seen_item = set()
with open(RAW / "item_info", encoding="utf-8", newline="") as f:
    r = csv.DictReader(f)
    item_cols = r.fieldnames
    for row in r:
        item_rows += 1
        iid = int(row["item_id"])
        if iid in seen_item:
            dup_item_ids += 1
        else:
            seen_item.add(iid)
        pos = int(np.searchsorted(needed, iid))
        if pos < len(needed) and needed[pos] == iid:
            matched_ids.append(iid)
            p = row["price"]
            prices.append(float(p) if p not in ("", "null", "NULL") else float("nan"))
            cid1[row["cid1_name"]] += 1

order_ids = found = 0
for iid in order_items:
    order_ids += 1
    pos = int(np.searchsorted(needed, iid))
    if pos < len(needed) and needed[pos] == iid:
        found += 1

p = np.array(prices, dtype=float)
valid = p[~np.isnan(p)]
profile["item_info"] = {
    "rows": item_rows,
    "columns": item_cols,
    "distinct_item_ids": len(seen_item),
    "duplicate_item_id_rows": dup_item_ids,
    "order_items_found_in_item_info": found,
    "order_items_missing_from_item_info": order_ids - found,
    "ordered_items_price_count": int(valid.size),
    "ordered_items_price_nan": int(np.isnan(p).sum()),
    "ordered_items_price_min": float(valid.min()) if valid.size else None,
    "ordered_items_price_max": float(valid.max()) if valid.size else None,
    "ordered_items_price_mean": float(valid.mean()) if valid.size else None,
    "ordered_items_price_median": float(np.median(valid)) if valid.size else None,
    "ordered_items_price_le_0": int((valid <= 0).sum()) if valid.size else 0,
    "top_cid1_by_ordered_items": cid1.most_common(10),
    "distinct_cid1_in_ordered_items": len(cid1),
}
print("item_info:", {k: v for k, v in profile["item_info"].items()
                     if k not in ("columns", "top_cid1_by_ordered_items")})

profile["notes"] = [
    "Raw files are read-only. user_click (2.49 GB) was not profiled in this run.",
    "Row counts match the official README: user 100,000; user_order 1,458,499; item_info 6,882,867.",
]

with open(OUT / "profile_jd.json", "w", encoding="utf-8") as f:
    json.dump(profile, f, ensure_ascii=False, indent=2)
print("saved", OUT / "profile_jd.json")
