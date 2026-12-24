"""Storage benchmark driver (Task 4.8).

Runs the three query types against the row-store, column-store and MOT copies of
fact_order_line. One warm-up run, then 3 measured runs. Saves every EXPLAIN ANALYZE
output to logs/bench_<engine>_run<k>.out and the median times to
evidence/benchmarks/task4_8_storage_times.csv.
"""
import re
import statistics
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = ROOT / "sql" / "storage_benchmarks" / "03_queries_template.sql"
LOGS = ROOT / "logs"
OUT = ROOT / "evidence" / "benchmarks"
OUT.mkdir(parents=True, exist_ok=True)
LOGS.mkdir(exist_ok=True)

TABLES = {
    "row": "fact_order_line_row",
    "column": "fact_order_line_col",
    "mot": "fact_order_line_mot",
}
RUNS = 4  # run 1 = warm-up

template = TEMPLATE.read_text(encoding="utf-8")
re_time = re.compile(r"Total runtime:\s*([0-9.]+)\s*ms")
re_part = re.compile(r"===Q(\d)")

rows = []
for engine, table in TABLES.items():
    sql = template.replace("@TABLE@", table)
    qfile = LOGS / f"bench_{engine}.sql"
    qfile.write_text(sql, encoding="utf-8")
    for run in range(1, RUNS + 1):
        out = LOGS / f"bench_{engine}_run{run}.out"
        with open(qfile, "rb") as fin, open(out, "wb") as fout:
            subprocess.run(
                ["docker", "exec", "-i", "og7e", "bash", "-c",
                 'su - omm -c "gsql -d cit6234 -p 5432 -a -q"'],
                stdin=fin, stdout=fout, stderr=subprocess.STDOUT, check=False)
        text = out.read_text(encoding="utf-8", errors="ignore")
        current = None
        times = {}
        for line in text.splitlines():
            m = re_part.search(line)
            if m:
                current = int(m.group(1))
            t = re_time.search(line)
            if t and current:
                times[current] = float(t.group(1))
        print(engine, "run", run, times)
        if run > 1:
            for q, ms in times.items():
                rows.append({"engine": engine, "table": table, "query": f"Q{q}",
                             "run": run, "total_runtime_ms": ms})

with open(OUT / "task4_8_storage_times.csv", "w", encoding="utf-8", newline="") as f:
    f.write("engine,table,query,run,total_runtime_ms\n")
    for r in rows:
        f.write(f"{r['engine']},{r['table']},{r['query']},{r['run']},{r['total_runtime_ms']}\n")

print("\nMEDIAN ms (3 measured runs)")
print(f"{'query':6} {'row':>10} {'column':>10} {'mot':>10}")
for q in ("Q1", "Q2", "Q3"):
    vals = {}
    for eng in TABLES:
        v = [r["total_runtime_ms"] for r in rows if r["engine"] == eng and r["query"] == q]
        vals[eng] = statistics.median(v) if v else float("nan")
    print(f"{q:6} {vals['row']:10.2f} {vals['column']:10.2f} {vals['mot']:10.2f}")
