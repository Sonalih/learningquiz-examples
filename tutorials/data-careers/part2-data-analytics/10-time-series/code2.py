# Data Careers with Python, lesson 10: Dates and time series in pandas
# Code sample 2 from the lesson.
# Learn it step by step on https://learningquiz.in

import pandas as pd

mixed = pd.Series(["03/04/2025", "15/04/2025"])
try:
    pd.to_datetime(mixed)
except ValueError as e:
    print("ValueError:", str(e).split(". You")[0])
print(pd.to_datetime(mixed, errors="coerce").dt.strftime("%Y-%m-%d").tolist())
print(pd.to_datetime(mixed, format="%d/%m/%Y").dt.strftime("%Y-%m-%d").tolist())
