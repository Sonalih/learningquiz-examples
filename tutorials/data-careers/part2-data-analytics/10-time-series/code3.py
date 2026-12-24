# Data Careers with Python, lesson 10: Dates and time series in pandas
# Code sample 3 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np, pandas as pd

rng = np.random.default_rng(7)
days = pd.date_range("2025-01-01", periods=28, freq="D")
sales = pd.Series(100 + np.arange(28) * 2 + rng.integers(-15, 16, 28), index=days, name="sales")

print(sales.resample("W").sum())               # one total per week; weeks end on Sunday, the first and last weeks are partial
print(sales.rolling(7).mean().round(1).iloc[[5, 6, 7, 27]])   # 7-day moving average
