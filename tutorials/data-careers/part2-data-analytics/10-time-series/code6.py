# Data Careers with Python, lesson 10: Dates and time series in pandas
# Code sample 6 from the lesson.
# Learn it step by step on https://learningquiz.in

import pandas as pd

times = pd.to_datetime(["2025-03-01 23:30", "2025-03-02 00:15", "2025-03-02 01:10"])
orders = pd.Series(1, index=times.tz_localize("UTC"))
print(orders.resample("D").sum().tolist())            # per UTC day
local = orders.tz_convert("Asia/Kolkata")
print(local.index.strftime("%d %b %H:%M").tolist())
print(local.resample("D").sum().tolist())             # per day in India
