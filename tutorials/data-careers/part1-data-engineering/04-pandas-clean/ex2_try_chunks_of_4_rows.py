# Data Careers with Python, lesson 4: Loading and cleaning data with pandas
# Example 2, try this change: Chunks of 4 rows.
# Learn it step by step on https://learningquiz.in

import io
import pandas as pd

RAW = "order_id,amount\n" + "\n".join(f"{i},{(i * 7) % 50 + 5}" for i in range(1, 13)) + "\n"

total, rows = 0, 0
for chunk in pd.read_csv(io.StringIO(RAW), chunksize=4):   # 4 rows at a time
    rows += len(chunk)
    total += chunk["amount"].sum()
    print("chunk of", len(chunk), "rows, running total", total)
print(rows, "rows, total", total)
