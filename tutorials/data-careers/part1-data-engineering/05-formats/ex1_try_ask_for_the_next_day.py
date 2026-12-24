# Data Careers with Python, lesson 5: File formats and storage: CSV, JSON, Parquet, lake and warehouse
# Example 1, try this change: Ask for the next day.
# Learn it step by step on https://learningquiz.in

import io
import pandas as pd

rows = """event_time,user_id,action
2025-01-15 09:00,u1,view
2025-01-15 09:05,u2,buy
2025-01-16 10:00,u1,view
"""
df = pd.read_csv(io.StringIO(rows), parse_dates=["event_time"])
df["dt"] = df["event_time"].dt.date.astype(str)    # a partition column

# one 'folder' per day: this is what partitioning means
parts = {day: g.drop(columns="dt") for day, g in df.groupby("dt")}
print(sorted(parts))

# read back only the day and the columns we need
small = parts["2025-01-16"][["user_id", "event_time"]]
print(small.shape)
print(small)

# the same table in two text formats
print(len(df.to_csv(index=False)), "characters as CSV")
print(len(df.to_json(orient="records", lines=True)), "characters as JSON Lines")
print(df.dtypes.to_dict())
