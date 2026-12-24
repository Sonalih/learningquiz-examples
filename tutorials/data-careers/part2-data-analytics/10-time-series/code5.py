# Data Careers with Python, lesson 10: Dates and time series in pandas
# Code sample 5 from the lesson.
# Learn it step by step on https://learningquiz.in

import pandas as pd

sales = pd.Series([100, 110, 99, 120],
                  index=pd.date_range("2025-03-03", periods=4, freq="D"))
out = pd.DataFrame({"sales": sales,
                    "yesterday": sales.shift(1),
                    "change": sales.diff(),
                    "pct": sales.pct_change().round(3)})
print(out)
