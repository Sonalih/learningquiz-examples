# Data Careers with Python, lesson 25: Sampling, standard error, the central limit theorem and confidence intervals
# Code sample 1 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
from scipy import stats

rng = np.random.default_rng(21)
times = rng.normal(30, 6, 80)                     # 80 delivery times in minutes
mean, s, n = times.mean(), times.std(ddof=1), len(times)

ci = stats.t.interval(0.95, df=n - 1, loc=mean, scale=stats.sem(times))
spread = np.percentile(times, [2.5, 97.5])
t = stats.t.ppf(0.975, n - 1)
pred = (mean - t * s * np.sqrt(1 + 1 / n), mean + t * s * np.sqrt(1 + 1 / n))
print("95% CI for the mean      :", np.round(ci, 1))
print("middle 95% of deliveries :", np.round(spread, 1))
print("95% interval for the next:", np.round(pred, 1))
print("share of deliveries inside the CI:", round(float(np.mean((times >= ci[0]) & (times <= ci[1]))), 2))
