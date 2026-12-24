# Data Careers with Python, lesson 26: Hypothesis tests: t-test, p-values, chi-square and the two kinds of error
# Code sample 3 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
from scipy import stats

rng = np.random.default_rng(12)
a = rng.normal(100, 15, 8)
b = rng.normal(112, 15, 8)                    # a real +12 point difference, but only 8 users per group
res = stats.ttest_ind(b, a, equal_var=False)
ci = res.confidence_interval(0.95)
print("p-value:", round(res.pvalue, 3), "(not below 0.05)")
print("observed difference:", round(b.mean() - a.mean(), 1))
print("95% interval for the difference:", round(ci.low, 1), "to", round(ci.high, 1))
