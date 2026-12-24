# Data Careers with Python, lesson 6: Orchestrating with Airflow: DAGs, schedules, retries and idempotency
# Example 2, try this change: Upsert on a key.
# Learn it step by step on https://learningquiz.in

import sqlite3

SOURCE = [("o1", 120.0), ("o2", 80.0), ("o3", 45.5), ("o4", 210.0), ("o5", 15.0)]   # Nov 6's orders

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE revenue (day TEXT, order_id TEXT, amount REAL)")
db.execute("INSERT INTO revenue VALUES ('2026-11-05', 'p1', 60.0), ('2026-11-05', 'p2', 99.5)")  # yesterday, loaded already

def total(day):
    n, s = db.execute("SELECT COUNT(*), SUM(amount) FROM revenue WHERE day = ?", (day,)).fetchone()
    return f"{n} rows, revenue {s}"

db.execute("DROP TABLE revenue")        # a table with a key to match on
db.execute("CREATE TABLE revenue (day TEXT, order_id TEXT, amount REAL, PRIMARY KEY (day, order_id))")

def load(day, source):                  # upsert: update rows that exist, insert the rest
    with db:
        db.executemany(
            "INSERT INTO revenue VALUES (?, ?, ?) "
            "ON CONFLICT (day, order_id) DO UPDATE SET amount = excluded.amount",
            [(day, i, a) for i, a in source])

load("2026-11-06", SOURCE)
print("after run 1:", total("2026-11-06"))
load("2026-11-06", SOURCE)              # same day again: nothing doubles
print("after run 2:", total("2026-11-06"))
fixed = [("o3", 50.0) if i == "o3" else (i, a) for i, a in SOURCE]   # the source corrected one amount
load("2026-11-06", fixed)
print("after a fix:", total("2026-11-06"), "(o3 updated in place)")
