# Data Careers with Python, lesson 23: Descriptive statistics: mean, median, spread and outliers
# Code sample 1 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
import pandas as pd
from scipy import stats

rng = np.random.default_rng(1)
pay = pd.Series(np.append(rng.normal(52_000, 6_000, 99), 400_000))

print("mean   ", round(pay.mean()))
print("median ", round(pay.median()))
print("trimmed mean (10% each end):", round(stats.trim_mean(pay, 0.10)))
mad = (pay - pay.median()).abs().median()
print("std    ", round(pay.std()))
print("MAD    ", round(mad), " (scaled MAD", round(1.4826 * mad), ")")
print("IQR    ", round(pay.quantile(0.75) - pay.quantile(0.25)))
