# Data Careers with Python, lesson 23: Descriptive statistics: mean, median, spread and outliers
# Example 1, try this change: Draw the histogram.
# Learn it step by step on https://learningquiz.in

import numpy as np
import pandas as pd

rng = np.random.default_rng(1)
pay = pd.Series(np.append(rng.normal(52_000, 6_000, 99), 400_000))

print(pay.describe().round(0))
print("mean", round(pay.mean()), "median", round(pay.median()))
print("std (ddof=1):", round(pay.std()), "NumPy default (ddof=0):", round(np.std(pay.to_numpy())))

q1, q3 = pay.quantile([0.25, 0.75])
iqr = q3 - q1
mask = (pay < q1 - 1.5 * iqr) | (pay > q3 + 1.5 * iqr)
print("outliers:", pay[mask].round(0).tolist())
print("skew:", round(pay.skew(), 2))
import matplotlib.pyplot as plt
pay.plot(kind="hist", bins=20, title="Pay: one huge outlier")
plt.xlabel("pay"); plt.show()
