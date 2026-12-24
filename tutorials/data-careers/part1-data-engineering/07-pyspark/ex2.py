# Data Careers with Python, lesson 7: Big data with PySpark: DataFrames, lazy evaluation and partitions
# Example 2, original version.
# Learn it step by step on https://learningquiz.in

import zlib
import pandas as pd

# 2,000 invented orders: 55 percent from IN, like the 2,000,000-row test file used in this lesson
countries = ["IN"] * 55 + ["US"] * 15 + ["DE"] * 10 + ["BR"] * 8 + ["GB"] * 5 + ["FR"] * 3 + ["JP"] * 2 + ["NG"] * 2
orders = pd.DataFrame({"order_id": range(2000), "country": [countries[i % 100] for i in range(2000)]})

N = 8                                              # eight partitions
lookup = {c: zlib.crc32(c.encode()) % N for c in orders["country"].unique()}   # hash(key) modulo N
orders["partition"] = orders["country"].map(lookup)

sizes = orders.groupby("partition").size().reindex(range(N), fill_value=0)
for part, rows in sizes.items():
    print(f"partition {part}: {rows:5d} rows  {'#' * (rows // 40)}")
print("biggest vs average:", round(sizes.max() / sizes.mean(), 1), "x")
