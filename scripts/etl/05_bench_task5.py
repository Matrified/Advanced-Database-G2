"""Task 5 benchmark driver.

Stages (measured with EXPLAIN ANALYZE, 1 warm-up + 3 measured runs each):
  baseline   : fact_order_line (column-store, no index, no partition)
  indexes    : fact_order_line after 02_create_indexes.sql
  partitions : fact_order_line_part (partitioned copy, no index)
  both       : fact_order_line_part after 04_create_local_indexes.sql

Outputs: logs/opt_<stage>_run<k>.out, evidence/benchmarks/task5_optimisation_times.csv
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
LOGS.mkdir(exist_ok=True)

RUNS = 4  # run 1 = warm-up
GSUB = ["docker", "exec", "-i", "og7e", "bash", "-c", 'su - omm -c "gsql -d cit6234 -p 5432 -a -q"']
re_time = re.compile(r"Total runtime:\s*([0-9.]+)\s*ms")
template = TEMPLATE.read_text(encoding="utf-8")


def run_sql_file(path, log):
    with open(path, "rb") as fin, open(log, "wb") as fout:
        subprocess.run(GSUB, stdin=fin, stdout=fout, stderr=subprocess.STDOUT, check=False)
    return Path(log).read_text(encoding="utf-8", errors="ignore")


def measure(stage, table):
    sql = template.replace("@TABLE@", table)
    qfile = LOGS / f"opt_{stage}.sql"
    qfile.write_text(sql, encoding="utf-8")
    times = []
    for run in range(1, RUNS + 1):
        text = run_sql_file(qfile, LOGS / f"opt_{stage}_run{run}.out")
        found = re_time.findall(text)
        ms = float(found[-1]) if found else float("nan")
        print(f"{stage:11} run {run}: {ms:.2f} ms")
        if run > 1:
            times.append(ms)
    return times


results = {}

results["baseline"] = measure("baseline", "fact_order_line")

out = run_sql_file(ROOT / "sql/optimisation/02_create_indexes.sql", LOGS / "opt_02_create_indexes.out")
print("indexes created, errors:", out.count("ERROR"))
results["indexes_only"] = measure("indexes_only", "fact_order_line")

out = run_sql_file(ROOT / "sql/optimisation/03_create_partitioned_table.sql", LOGS / "opt_03_create_partitioned_table.out")
print("partitioned table created, errors:", out.count("ERROR"))
results["partitions_only"] = measure("partitions_only", "fact_order_line_part")

out = run_sql_file(ROOT / "sql/optimisation/04_create_local_indexes.sql", LOGS / "opt_04_create_local_indexes.out")
print("local indexes created, errors:", out.count("ERROR"))
results["both"] = measure("both", "fact_order_line_part")

with open(OUT / "task5_optimisation_times.csv", "w", encoding="utf-8", newline="") as f:
    f.write("stage,run,total_runtime_ms\n")
    for stage, vals in results.items():
        for i, v in enumerate(vals, start=2):
            f.write(f"{stage},{i},{v}\n")

print("\nStage summary (ms)")
base = statistics.median(results["baseline"])
for stage, vals in results.items():
    med = statistics.median(vals)
    print(f"{stage:16} median={med:8.2f}  runs={['%.2f' % v for v in vals]}  vs baseline={100 * (base - med) / base if base else 0:6.1f}% faster")
