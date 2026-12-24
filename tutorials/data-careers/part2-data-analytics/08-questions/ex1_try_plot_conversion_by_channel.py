# Data Careers with Python, lesson 8: From business question to metric: KPIs, grain and definitions
# Example 1, try this change: Plot conversion by channel.
# Learn it step by step on https://learningquiz.in

import pandas as pd

# Grain: one row per session. Definition: conversion rate = orders / sessions
sessions = pd.DataFrame({
    "session_id": [1, 2, 3, 4, 5, 6],
    "channel": ["email", "email", "ads", "ads", "ads", "organic"],
    "purchased": [1, 0, 0, 1, 0, 0],
})
kpi = (
    sessions.groupby("channel")
    .agg(sessions=("session_id", "count"), orders=("purchased", "sum"))
)
kpi["conversion_rate"] = kpi["orders"] / kpi["sessions"]
print(kpi)
import matplotlib.pyplot as plt
kpi["conversion_rate"].plot(kind="bar", title="Conversion rate by channel", ylim=(0, 1))
plt.show()
