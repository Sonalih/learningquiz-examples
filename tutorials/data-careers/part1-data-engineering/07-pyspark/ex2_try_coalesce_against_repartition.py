# Data Careers with Python, lesson 7: Big data with PySpark: DataFrames, lazy evaluation and partitions
# Example 2, try this change: coalesce against repartition.
# Learn it step by step on https://learningquiz.in

import numpy as np

start = [0, 0, 0, 240_000]          # after a heavy filter: 3 of 4 partitions are empty

def coalesce(sizes, n):             # glue neighbouring partitions together, no row moves between them
    n = min(n, len(sizes))          # coalesce can shrink the count but never grow it
    return [int(sum(group)) for group in np.array_split(sizes, n)]

def repartition(sizes, n):          # shuffle every row, then deal them out evenly
    total = sum(sizes)
    return [total // n + (1 if i < total % n else 0) for i in range(n)]

for n in (1, 2, 3, 4, 6):
    print(f"n={n}  coalesce:    {coalesce(start, n)}")
    print(f"     repartition: {repartition(start, n)}")
