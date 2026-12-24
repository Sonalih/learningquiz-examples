# Data Careers with Python, lesson 7: Big data with PySpark: DataFrames, lazy evaluation and partitions
# Example 2, try this change: Add a salt.
# Learn it step by step on https://learningquiz.in

import zlib
import pandas as pd

countries = ["IN"] * 55 + ["US"] * 15 + ["DE"] * 10 + ["BR"] * 8 + ["GB"] * 5 + ["FR"] * 3 + ["JP"] * 2 + ["NG"] * 2
orders = pd.DataFrame({"order_id": range(2000), "country": [countries[i % 100] for i in range(2000)]})

N = 8
SALTS = 4                                          # split every key into 4 sub-keys
orders["salt"] = orders["order_id"] % SALTS        # any spread-out column works as a salt
orders["key"] = orders["country"] + "_" + orders["salt"].astype(str)
lookup = {k: zlib.crc32(k.encode()) % N for k in orders["key"].unique()}
orders["partition"] = orders["key"].map(lookup)

sizes = orders.groupby("partition").size().reindex(range(N), fill_value=0)
for part, rows in sizes.items():
    print(f"partition {part}: {rows:5d} rows  {'#' * (rows // 40)}")
print("biggest vs average:", round(sizes.max() / sizes.mean(), 1), "x")
