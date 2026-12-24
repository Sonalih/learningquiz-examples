# Data Careers with Python, lesson 24: Probability and distributions with SciPy: normal, binomial and z-scores
# Example 1, try this change: Change the passing mark.
# Learn it step by step on https://learningquiz.in

import numpy as np
from scipy import stats

# Exam scores ~ Normal(mean 70, sd 10)
exam = stats.norm(loc=70, scale=10)
print("P(score <= 60):", round(exam.cdf(60), 4))
print("90th percentile:", round(exam.ppf(0.90), 2))
print("z for 85:", (85 - 70) / 10)

# 10 emails, each opened with probability 0.3
print("P(exactly 4 opens):", round(stats.binom.pmf(4, n=10, p=0.3), 4))
print("P(4 or fewer):", round(stats.binom.cdf(4, n=10, p=0.3), 4))

scores = np.array([62, 70, 74, 81, 93])
print(stats.zscore(scores, ddof=1).round(2))
