# Data Careers with Python, lesson 17: Missing data: drop it, fill it, or flag it
# Code sample 2 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
import pandas as pd

df = pd.DataFrame({"age": [34, 29, np.nan, 41, 52, np.nan],
                   "city": ["Pune", None, "Delhi", "Pune", "Mumbai", "Delhi"],
                   "income": [52000, 48000, 61000, np.nan, 90000, 45000]})
print("dropna():            ", df.dropna().shape)
print("dropna(subset=age):  ", df.dropna(subset=["age"]).shape)
print("dropna(thresh=2):    ", df.dropna(thresh=2).shape)      # keep rows with at least 2 real values
