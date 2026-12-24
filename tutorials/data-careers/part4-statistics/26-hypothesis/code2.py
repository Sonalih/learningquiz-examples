# Data Careers with Python, lesson 26: Hypothesis tests: t-test, p-values, chi-square and the two kinds of error
# Code sample 2 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
from scipy import stats

rng = np.random.default_rng(31)
a = rng.normal(100, 15, 200_000)
b = rng.normal(100.5, 15, 200_000)            # half a point on a scale with sd 15
res = stats.ttest_ind(a, b, equal_var=False)
pooled = np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2)
print(f"p-value: {res.pvalue:.1e}")
print("difference in means:", round(b.mean() - a.mean(), 3))
print("Cohen's d:", round((b.mean() - a.mean()) / pooled, 3))
