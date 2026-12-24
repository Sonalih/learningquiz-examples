# Data Careers with Python, lesson 6: Orchestrating with Airflow: DAGs, schedules, retries and idempotency
# Example 2, original version.
# Learn it step by step on https://learningquiz.in

import sqlite3

SOURCE = [("o1", 120.0), ("o2", 80.0), ("o3", 45.5), ("o4", 210.0), ("o5", 15.0)]   # Nov 6's orders

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE revenue (day TEXT, order_id TEXT, amount REAL)")
db.execute("INSERT INTO revenue VALUES ('2026-11-05', 'p1', 60.0), ('2026-11-05', 'p2', 99.5)")  # yesterday, loaded already

def total(day):
    n, s = db.execute("SELECT COUNT(*), SUM(amount) FROM revenue WHERE day = ?", (day,)).fetchone()
    return f"{n} rows, revenue {s}"

def load(day):                          # appends: runs twice, writes twice
    with db:
        db.executemany("INSERT INTO revenue VALUES (?, ?, ?)", [(day, i, a) for i, a in SOURCE])

load("2026-11-06")
print("after run 1:", total("2026-11-06"))
load("2026-11-06")                      # a retry, or a re-run for the same day
print("after run 2:", total("2026-11-06"))
