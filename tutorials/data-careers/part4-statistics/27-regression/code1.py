# Data Careers with Python, lesson 27: Linear regression with statsmodels: coefficients, R-squared and residuals
# Code sample 1 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
import pandas as pd

rng = np.random.default_rng(10)
ability = rng.normal(70, 8, 1_000)                 # each student's stable skill
test1 = ability + rng.normal(0, 8, 1_000)          # exam day luck
test2 = ability + rng.normal(0, 8, 1_000)          # a different day, different luck
df = pd.DataFrame({"test1": test1, "test2": test2})

top = df[df["test1"] >= df["test1"].quantile(0.90)]
bottom = df[df["test1"] <= df["test1"].quantile(0.10)]
print("top 10%    test1 -> test2:", round(top["test1"].mean(), 1), "->", round(top["test2"].mean(), 1))
print("bottom 10% test1 -> test2:", round(bottom["test1"].mean(), 1), "->", round(bottom["test2"].mean(), 1))
print("everyone   test1 -> test2:", round(df["test1"].mean(), 1), "->", round(df["test2"].mean(), 1))
