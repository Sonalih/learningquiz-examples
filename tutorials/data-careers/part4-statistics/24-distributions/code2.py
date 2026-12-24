# Data Careers with Python, lesson 24: Probability and distributions with SciPy: normal, binomial and z-scores
# Code sample 2 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
from scipy import stats

rng = np.random.default_rng(3)
sample = rng.binomial(n=10, p=0.3, size=20_000)      # 20,000 days of "10 emails, 30% open"
print("k  simulated  pmf")
for k in range(0, 8):
    print(k, round(float(np.mean(sample == k)), 4), round(stats.binom.pmf(k, 10, 0.3), 4))
