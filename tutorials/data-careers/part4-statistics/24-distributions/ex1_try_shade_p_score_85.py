# Data Careers with Python, lesson 24: Probability and distributions with SciPy: normal, binomial and z-scores
# Example 1, try this change: Shade P(score <= 85).
# Learn it step by step on https://learningquiz.in

import numpy as np
from scipy import stats

# Exam scores ~ Normal(mean 70, sd 10)
exam = stats.norm(loc=70, scale=10)
print("P(score <= 85):", round(exam.cdf(85), 4))
print("90th percentile:", round(exam.ppf(0.90), 2))
print("z for 85:", (85 - 70) / 10)

# 10 emails, each opened with probability 0.3
print("P(exactly 4 opens):", round(stats.binom.pmf(4, n=10, p=0.3), 4))
print("P(4 or fewer):", round(stats.binom.cdf(4, n=10, p=0.3), 4))

scores = np.array([62, 70, 74, 81, 93])
print(stats.zscore(scores, ddof=1).round(2))
import matplotlib.pyplot as plt
xs = np.linspace(40, 100, 200)
plt.plot(xs, exam.pdf(xs))
plt.fill_between(xs, exam.pdf(xs), where=xs <= 85, alpha=0.3)
plt.title("P(score <= 85) is the shaded area"); plt.show()
