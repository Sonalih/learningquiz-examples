# Data Careers with Python, lesson 6: Orchestrating with Airflow: DAGs, schedules, retries and idempotency
# Example 2, try this change: Replace the day in one transaction.
# Learn it step by step on https://learningquiz.in

import sqlite3

SOURCE = [("o1", 120.0), ("o2", 80.0), ("o3", 45.5), ("o4", 210.0), ("o5", 15.0)]   # Nov 6's orders

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE revenue (day TEXT, order_id TEXT, amount REAL)")
db.execute("INSERT INTO revenue VALUES ('2026-11-05', 'p1', 60.0), ('2026-11-05', 'p2', 99.5)")  # yesterday, loaded already

def total(day):
    n, s = db.execute("SELECT COUNT(*), SUM(amount) FROM revenue WHERE day = ?", (day,)).fetchone()
    return f"{n} rows, revenue {s}"

def load(day, crash_after=None):        # replaces the day inside one transaction
    with db:                            # commit if the block succeeds, roll back if it raises
        db.execute("DELETE FROM revenue WHERE day = ?", (day,))
        for n, (order_id, amount) in enumerate(SOURCE):
            if crash_after is not None and n == crash_after:
                raise RuntimeError("worker died")
            db.execute("INSERT INTO revenue VALUES (?, ?, ?)", (day, order_id, amount))

load("2026-11-06")
print("after run 1:       ", total("2026-11-06"))
try:
    load("2026-11-06", crash_after=3)
except RuntimeError as err:
    print("crash:", err)
print("after the crash:   ", total("2026-11-06"), "(rolled back, nothing changed)")
load("2026-11-06")                      # Airflow's retry
print("after the retry:   ", total("2026-11-06"))
print("Nov 5 untouched:   ", total("2026-11-05"))
