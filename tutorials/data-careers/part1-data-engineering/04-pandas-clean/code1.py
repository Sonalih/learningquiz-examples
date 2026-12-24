# Data Careers with Python, lesson 4: Loading and cleaning data with pandas
# Code sample 1 from the lesson.
# Learn it step by step on https://learningquiz.in

import pandas as pd

print(pd.Series(["india", "germany"]).dtype)
print(pd.to_datetime(pd.Series(["2025-01-03"])).dtype)

df = pd.DataFrame({"qty": [1, 2, 3]})
col = df["qty"]
col.iloc[0] = 99                      # change the extracted column ...
print(df["qty"].tolist())             # ... does the DataFrame notice?
