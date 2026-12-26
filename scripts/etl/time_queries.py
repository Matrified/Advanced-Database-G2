"""Time the Task 4.8 and Task 5 queries.

Every query runs 6 times in one session. The first run warms the cache and is not counted.
The result is the median of the other 5, taken from "Total runtime" in EXPLAIN ANALYZE.

Usage: python scripts/etl/time_queries.py storage | task5 | task5_extra
"""
import csv
import re
import statistics
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUNS = 6


def gsql(sql):
    cmd = ["docker", "exec", "-i", "og7e", "su", "-", "omm", "-c", "gsql -d cit6234 -p 5432 -q"]
    out = subprocess.run(cmd, input=sql.encode(), capture_output=True, check=True)
    text = (out.stdout + out.stderr).decode()
    if "ERROR" in text:
        sys.exit(text)
    return text


def median_of(sql, setup=""):
    text = gsql(setup + (sql + "\n") * RUNS)
    times = [float(x) for x in re.findall(r"Total runtime: ([\d.]+) ms", text)]
    assert len(times) == RUNS, text
    return text, times[1:]


rows = []
if sys.argv[1] == "storage":
    source = (ROOT / "sql/storage_benchmarks/02_queries.sql").read_text(encoding="utf-8")
    queries = re.findall(r"EXPLAIN ANALYZE.*?;", source, re.S)
    for number, query in enumerate(queries, start=1):
        for engine in ("row", "col", "mot"):
            text, times = median_of(query.replace("_row", "_" + engine))
            (ROOT / f"logs/t48_q{number}_{engine}.out").write_text(text, encoding="utf-8")
            rows.append([f"Q{number}", engine, *times, statistics.median(times)])
elif sys.argv[1] == "task5_extra":
    # What helps when indexes and partitions do not: a rewritten query, or more sort memory.
    original = "EXPLAIN ANALYZE\n" + (ROOT / "sql/analytical_queries/01_complex_query.sql").read_text(encoding="utf-8")
    rewritten = "EXPLAIN ANALYZE\n" + (ROOT / "sql/optimisation/02_rewritten_query.sql").read_text(encoding="utf-8")
    tests = [("rewritten", v, rewritten, "") for v in ("t5_plain", "t5_index", "t5_part", "t5_both")]
    tests.append(("work_mem_256MB", "t5_plain", original, "SET work_mem = '256MB';\n"))
    for name, version, query, setting in tests:
        text, times = median_of(query, f"SET search_path = {version}, public;\n{setting}")
        (ROOT / f"logs/t5_extra_{name}_{version}.out").write_text(text, encoding="utf-8")
        rows.append([name, version, *times, statistics.median(times)])
else:
    query = "EXPLAIN ANALYZE\n" + (ROOT / "sql/analytical_queries/01_complex_query.sql").read_text(encoding="utf-8")
    for version in ("t5_plain", "t5_index", "t5_part", "t5_both"):
        text, times = median_of(query, f"SET search_path = {version}, public;\n")
        (ROOT / f"logs/{version}.out").write_text(text, encoding="utf-8")
        rows.append([version, "", *times, statistics.median(times)])

with open(ROOT / f"logs/times_{sys.argv[1]}.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["test", "engine", "run2", "run3", "run4", "run5", "run6", "median_ms"])
    w.writerows(rows)
for r in rows:
    print(r)
