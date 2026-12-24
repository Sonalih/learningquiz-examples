# Data Careers with Python, lesson 25: Sampling, standard error, the central limit theorem and confidence intervals
# Example 1, try this change: Histogram of the bootstrap means.
# Learn it step by step on https://learningquiz.in

import numpy as np
from scipy import stats

rng = np.random.default_rng(7)
sample = rng.exponential(scale=30, size=60)   # skewed data, true mean 30

mean = sample.mean()
se = stats.sem(sample)                        # std(ddof=1) / sqrt(n)
print(f"mean={mean:.2f}  SE={se:.2f}")

lo, hi = stats.t.interval(0.95, df=len(sample) - 1, loc=mean, scale=se)
print(f"95% t-interval: ({lo:.2f}, {hi:.2f})")

# Bootstrap: resample with replacement, recompute the mean many times
boots = rng.choice(sample, size=(10_000, len(sample)), replace=True).mean(axis=1)
print("95% bootstrap:", np.percentile(boots, [2.5, 97.5]).round(2))
import matplotlib.pyplot as plt
plt.hist(boots, bins=40)
plt.axvline(30, color="k", linestyle="--", label="true mean")
plt.title("10,000 bootstrap means"); plt.legend(); plt.show()
