# Data Careers with Python, lesson 6: Orchestrating with Airflow: DAGs, schedules, retries and idempotency
# Example 1, try this change: The API fails 5 times.
# Learn it step by step on https://learningquiz.in

# expect-error: this version stops with an error on purpose, so you can see the message.

from graphlib import TopologicalSorter

RUNS = {"extract": 0, "load": 0}
FAIL_FIRST = {"extract": 5}               # extract fails once, like a flaky API
warehouse = {}                             # a pretend table: date -> rows

def extract(ds):
    RUNS["extract"] += 1
    if RUNS["extract"] <= FAIL_FIRST["extract"]:
        raise ConnectionError("source API timed out")
    return f"/data/raw/sales_{ds}.csv"

def load(ds, path):                        # idempotent: replace this date, never append
    RUNS["load"] += 1
    warehouse[ds] = f"rows from {path}"
    print(f"  load: replaced {ds} with rows from {path}")

DAG = {"extract": set(), "load": {"extract"}}   # load depends on extract

def run_dag(ds, retries=3):
    results = {}
    for task in TopologicalSorter(DAG).static_order():
        for attempt in range(1, retries + 2):
            try:
                if task == "extract":
                    results[task] = extract(ds)
                else:
                    load(ds, results["extract"])
                print(f"{task}: ok on attempt {attempt}")
                break
            except Exception as err:
                print(f"{task}: attempt {attempt} failed ({err})")
                if attempt > retries:
                    raise
    return results

run_dag("2025-01-15")
run_dag("2025-01-15")                      # run the same day again (a backfill): same result
print("warehouse:", warehouse, "| load ran", RUNS["load"], "times")
