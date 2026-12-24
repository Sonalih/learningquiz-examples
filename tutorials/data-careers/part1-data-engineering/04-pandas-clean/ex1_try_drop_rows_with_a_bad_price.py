# Data Careers with Python, lesson 4: Loading and cleaning data with pandas
# Example 1, try this change: Drop rows with a bad price.
# Learn it step by step on https://learningquiz.in

import io
import pandas as pd

RAW = """order_id,order_date,qty,unit_price,country
1,2025-01-03,2,9.50, india
2,2025-01-04,,24.00,GERMANY
2,2025-01-04,,24.00,GERMANY
,2025-01-05,1,5.00,india
4,not a date,3,abc,Brazil
"""
df = pd.read_csv(io.StringIO(RAW))                 # in a real project: pd.read_csv("orders.csv")
print(df.isna().sum())                             # how many gaps per column?

df = df.drop_duplicates(subset=["order_id"]).dropna(subset=["order_id"]).copy()
df["order_date"] = pd.to_datetime(df["order_date"], format="%Y-%m-%d", errors="coerce")   # one vectorised call; bad dates become NaT
df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
df["country"] = df["country"].str.strip().str.title()
df = df.dropna(subset=["unit_price"])
df["qty"] = df["qty"].fillna(1).astype("int64")
print(df.dtypes)
print(df)
