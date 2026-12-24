# Data Careers with Python, lesson 4: Loading and cleaning data with pandas
# Example 2, try this change: Keep only the big orders.
# Learn it step by step on https://learningquiz.in

import io
import pandas as pd

RAW = "order_id,amount\n" + "\n".join(f"{i},{(i * 7) % 50 + 5}" for i in range(1, 13)) + "\n"

keep = []
for chunk in pd.read_csv(io.StringIO(RAW), chunksize=5):   # 5 rows at a time
    keep.append(chunk[chunk["amount"] > 40])               # keep only the big orders
big = pd.concat(keep)
print(len(big), "big orders")
print(big)
