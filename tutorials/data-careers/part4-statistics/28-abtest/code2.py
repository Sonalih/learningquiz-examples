# Data Careers with Python, lesson 28: A/B testing: sample size, power, multiple tests and correlation vs causation
# Code sample 2 from the lesson.
# Learn it step by step on https://learningquiz.in

from scipy import stats

# Planned a 50/50 split of 20,400 users
for a, b in [(10_200, 10_200), (10_100, 10_300), (9_800, 10_600)]:
    chi2, p = stats.chisquare([a, b])
    print(f"split {a} / {b}: p = {p:.4f}")
