# Data Careers with Python, lesson 10: Dates and time series in pandas
# Code sample 1 from the lesson.
# Learn it step by step on https://learningquiz.in

import pandas as pd

raw = pd.Series(["03/04/2025", "05/04/2025", "11/04/2025"])   # the sheet came from a UK office
show = lambda s: s.dt.strftime("%d %b %Y").tolist()
print("default      :", show(pd.to_datetime(raw)))
print("dayfirst=True:", show(pd.to_datetime(raw, dayfirst=True)))
print("format given :", show(pd.to_datetime(raw, format="%d/%m/%Y")))
