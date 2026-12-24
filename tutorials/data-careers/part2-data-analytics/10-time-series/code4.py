# Data Careers with Python, lesson 10: Dates and time series in pandas
# Code sample 4 from the lesson.
# Learn it step by step on https://learningquiz.in

import pandas as pd

s = pd.Series([5, 7, 6], index=pd.to_datetime(["2025-01-01", "2025-01-02", "2025-01-05"]))
print(s.resample("D").sum().tolist())    # missing days become 0
print(s.resample("D").mean().tolist())   # missing days stay NaN
