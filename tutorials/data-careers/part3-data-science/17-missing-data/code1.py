# Data Careers with Python, lesson 17: Missing data: drop it, fill it, or flag it
# Code sample 1 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
import pandas as pd

df = pd.DataFrame({"age": [34, 29, np.nan, 41, 52, np.nan],
                   "city": ["Pune", None, "Delhi", "Pune", "Mumbai", "Delhi"],
                   "income": [52000, 48000, 61000, np.nan, 90000, 45000]})
print(df.isna().sum())
print("share missing:", df.isna().mean().round(2).to_dict())
print("rows with any gap:", int(df.isna().any(axis=1).sum()), "of", len(df))
