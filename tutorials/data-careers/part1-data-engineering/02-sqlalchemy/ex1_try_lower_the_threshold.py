# Data Careers with Python, lesson 2: Databases and SQL from Python with SQLAlchemy
# Example 1, try this change: Lower the threshold.
# Learn it step by step on https://learningquiz.in

import pandas as pd
from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///:memory:")

with engine.begin() as conn:                       # commits at the end of the block
    conn.execute(text("CREATE TABLE orders (id INTEGER, customer TEXT, total REAL)"))
    conn.execute(
        text("INSERT INTO orders VALUES (:id, :customer, :total)"),
        [{"id": 1, "customer": "Asha", "total": 40.0},
         {"id": 2, "customer": "Ben", "total": 12.5}],
    )

with engine.connect() as conn:                     # read-only work
    sql = text("SELECT customer, total FROM orders WHERE total > :min_total")
    df = pd.read_sql(sql, conn, params={"min_total": 10})
print(df)
