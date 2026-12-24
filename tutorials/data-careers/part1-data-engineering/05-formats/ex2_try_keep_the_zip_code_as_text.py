# Data Careers with Python, lesson 5: File formats and storage: CSV, JSON, Parquet, lake and warehouse
# Example 2, try this change: Keep the zip code as text.
# Learn it step by step on https://learningquiz.in

import io
import pandas as pd

CSV = """order_id,zip,amount,note
1,02134,19.5,"fragile, handle with care"
2,10001,7.25,gift
3,94105,120.0,"say ""hi"" twice"
"""

df = pd.read_csv(io.StringIO(CSV), dtype={"zip": str})   # say it is text
print(df["zip"].tolist())
print(df["note"].tolist())
print(df["amount"].sum())
