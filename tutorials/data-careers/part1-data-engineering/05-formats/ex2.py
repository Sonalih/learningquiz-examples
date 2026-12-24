# Data Careers with Python, lesson 5: File formats and storage: CSV, JSON, Parquet, lake and warehouse
# Example 2, original version.
# Learn it step by step on https://learningquiz.in

import io
import pandas as pd

CSV = """order_id,zip,amount,note
1,02134,19.5,"fragile, handle with care"
2,10001,7.25,gift
3,94105,120.0,"say ""hi"" twice"
"""

df = pd.read_csv(io.StringIO(CSV))
print(df["zip"].tolist())             # what happened to 02134?
print(df["note"].tolist())            # commas and quotes inside values survived
print(df["amount"].sum())
