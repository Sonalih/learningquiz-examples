# Data Careers with Python, lesson 17: Missing data: drop it, fill it, or flag it
# Code sample 4 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
import pandas as pd

df = pd.DataFrame({"age": [34, 29, np.nan, 41, 52, np.nan]})
df["age_missing"] = df["age"].isna().astype(int)     # remember where the gap was
df["age"] = df["age"].fillna(df["age"].median())
print(df)
