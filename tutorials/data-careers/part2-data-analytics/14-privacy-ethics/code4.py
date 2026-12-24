# Data Careers with Python, lesson 14: Personal data, privacy and fair reporting
# Code sample 4 from the lesson.
# Learn it step by step on https://learningquiz.in

import pandas as pd

people = pd.DataFrame({
    "postcode": ["AB1"] * 5 + ["CD2"] * 6 + ["EF3"],
    "spend": [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 500],
})
report = people.groupby("postcode").agg(customers=("spend", "size"), avg_spend=("spend", "mean")).round(1)
MIN_GROUP = 5                                          # a policy choice, not a law of nature
report["avg_spend"] = report["avg_spend"].where(report["customers"] >= MIN_GROUP)
report["customers"] = report["customers"].where(report["customers"] >= MIN_GROUP)
print(report)
