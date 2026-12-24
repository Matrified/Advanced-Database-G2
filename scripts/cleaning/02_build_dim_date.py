"""Build dim_date.csv for the JD order period (2018-02-18 to 2019-02-18).

Holiday source: official State Council of China holiday schedules
  - 2018: 国办发明电〔2017〕12号 (General Office of the State Council notice on 2018 holidays)
  - 2019: 国办发明电〔2018〕15号 (notice on 2019 holidays)
These are calendar reference data, not business data.

Output: data/cleaned/dim_date.csv
"""
import csv
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "cleaned" / "dim_date.csv"

START = date(2018, 2, 18)
END = date(2019, 2, 18)

holidays = {}


def add(y, m, d1, d2, name):
    cur = date(y, m, d1)
    last = date(y, m, d2)
    while cur <= last:
        holidays[cur] = name
        cur += timedelta(days=1)


# 2018 State Council schedule (dates inside the order window only)
add(2018, 2, 15, 21, "Spring Festival (春节)")
add(2018, 4, 5, 7, "Qingming Festival (清明节)")
add(2018, 4, 29, 30, "Labour Day (劳动节)")
add(2018, 5, 1, 1, "Labour Day (劳动节)")
add(2018, 6, 16, 18, "Dragon Boat Festival (端午节)")
add(2018, 9, 22, 24, "Mid-Autumn Festival (中秋节)")
add(2018, 10, 1, 7, "National Day (国庆节)")
# 2019 State Council schedule (dates inside the order window only)
add(2019, 1, 1, 1, "New Year's Day (元旦)")
add(2019, 2, 4, 10, "Spring Festival (春节)")

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]

rows = 0
hol_rows = 0
with open(OUT, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["date_key", "full_date", "day_of_week", "day_name", "day_of_month", "month_number",
                "month_name", "quarter", "year", "week_of_year", "year_month", "is_weekend",
                "is_holiday", "holiday_name"])
    cur = START
    while cur <= END:
        iso = cur.isocalendar()
        hol = holidays.get(cur)
        w.writerow([int(cur.strftime("%Y%m%d")), cur.isoformat(), iso[2], DAYS[cur.weekday()],
                    cur.day, cur.month, MONTHS[cur.month - 1], (cur.month - 1) // 3 + 1, cur.year,
                    iso[1], cur.year * 100 + cur.month, "true" if cur.weekday() >= 5 else "false",
                    "true" if hol else "false", hol or ""])
        rows += 1
        hol_rows += 1 if hol else 0
        cur += timedelta(days=1)
print("dim_date rows:", rows, "holiday dates:", hol_rows, "->", OUT)
