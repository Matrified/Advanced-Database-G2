"""Task 5 supplement: effect of parallel query execution (query_dop) on the Task 4.4 query.

Reason: with query_dop = 1 the query spends ~93% of its time in a serial
COUNT(DISTINCT user_key) sort, so indexes and partitions alone give little gain.
This script measures the same query with SET query_dop = 4 on
  * fact_order_line       (column-store, indexes created in Task 5)
  * fact_order_line_part  (partitioned + local indexes)
Warm-up run + 3 measured runs each. Output: evidence/benchmarks/task5_dop_supplement.csv
"""
import re
import statistics
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = ROOT / "sql" / "optimisation" / "01_task5_query_template.sql"
LOGS = ROOT / "logs"
OUT = ROOT / "evidence" / "benchmarks"
OUT.mkdir(parents=True, exist_ok=True)
GSUB = ["docker", "exec", "-i", "og7e", "bash", "-c", 'su - omm -c "gsql -d cit6234 -p 5432 -a -q"']
re_time = re.compile(r"Total runtime:\s*([0-9.]+)\s*ms")
template = TEMPLATE.read_text(encoding="utf-8")

rows = []
for label, table in (("dop4_fact_indexed", "fact_order_line"), ("dop4_partitioned_indexed", "fact_order_line_part")):
    sql = "SET query_dop = 4;\n" + template.replace("@TABLE@", table)
    qfile = LOGS / f"opt_dop4_{label}.sql"
    qfile.write_text(sql, encoding="utf-8")
    times = []
    for run in range(1, 5):
        log = LOGS / f"opt_dop4_{label}_run{run}.out"
        with open(qfile, "rb") as fin, open(log, "wb") as fout:
            subprocess.run(GSUB, stdin=fin, stdout=fout, stderr=subprocess.STDOUT, check=False)
        found = re_time.findall(log.read_text(encoding="utf-8", errors="ignore"))
        ms = float(found[-1]) if found else float("nan")
        print(label, "run", run, f"{ms:.2f} ms")
        if run > 1:
            times.append(ms)
    rows.append((label, table, times))

with open(OUT / "task5_dop_supplement.csv", "w", encoding="utf-8", newline="") as f:
    f.write("config,table,run,total_runtime_ms\n")
    for label, table, times in rows:
        for i, v in enumerate(times, start=2):
            f.write(f"{label},{table},{i},{v}\n")

print("median ms:", {label: round(statistics.median(t), 2) for label, _, t in rows})
