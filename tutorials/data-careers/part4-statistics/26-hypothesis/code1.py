# Data Careers with Python, lesson 26: Hypothesis tests: t-test, p-values, chi-square and the two kinds of error
# Code sample 1 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
from scipy import stats

rng = np.random.default_rng(2025)
a = rng.normal(100, 15, (5_000, 50))
b = rng.normal(100, 15, (5_000, 50))         # same population: there is NO real difference
p = stats.ttest_ind(a, b, axis=1, equal_var=False).pvalue
print("A/A tests run               :", len(p))
print("p below 0.05 (false alarms) :", int((p < 0.05).sum()), f"({(p < 0.05).mean():.1%})")
print("p below 0.01                :", int((p < 0.01).sum()), f"({(p < 0.01).mean():.1%})")
counts, _ = np.histogram(p, bins=np.linspace(0, 1, 6))
print("p-values in fifths, 0 to 1  :", counts.tolist())
