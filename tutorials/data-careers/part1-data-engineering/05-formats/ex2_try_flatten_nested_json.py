# Data Careers with Python, lesson 5: File formats and storage: CSV, JSON, Parquet, lake and warehouse
# Example 2, try this change: Flatten nested JSON.
# Learn it step by step on https://learningquiz.in

import io
import pandas as pd

CSV = """order_id,zip,amount,note
1,02134,19.5,"fragile, handle with care"
2,10001,7.25,gift
3,94105,120.0,"say ""hi"" twice"
"""

events = [
    {"id": 1, "user": {"name": "Asha", "city": "Pune"}, "tags": ["new", "mobile"]},
    {"id": 2, "user": {"name": "Ben", "city": "Leeds"}, "tags": []},
]
flat = pd.json_normalize(events)            # nested keys become columns
print(flat.columns.tolist())
print(flat["user.city"].tolist())
print(flat["tags"].tolist())                # lists stay as lists: one more step to flatten
