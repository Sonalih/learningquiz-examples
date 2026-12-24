# Data Careers with Python, lesson 14: Personal data, privacy and fair reporting
# Code sample 5 from the lesson.
# Learn it step by step on https://learningquiz.in

import pandas as pd

events = pd.DataFrame({"user": ["a", "b", "c", "d"],
                       "last_seen": pd.to_datetime(["2023-01-10", "2024-08-01", "2025-05-20", "2025-06-15"])})
today = pd.Timestamp("2025-06-30")                     # fixed here so the output never changes
cutoff = today - pd.DateOffset(years=1)
keep = events[events["last_seen"] >= cutoff]
print("cutoff:", cutoff.date(), "| kept", len(keep), "of", len(events), "->", keep["user"].tolist())
