# Data Careers with Python, lesson 17: Missing data: drop it, fill it, or flag it
# Code sample 3 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
import pandas as pd

income = pd.Series([40, 42, 45, 47, 50, 52, 55, 2000, np.nan, np.nan])   # one huge value
print("mean:  ", round(income.mean(), 1))
print("median:", income.median())
print(income.fillna(income.median()).tolist())
