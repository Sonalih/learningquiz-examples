# Data Careers with Python, lesson 28: A/B testing: sample size, power, multiple tests and correlation vs causation
# Code sample 1 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
from statsmodels.stats.proportion import proportions_ztest, confint_proportions_2indep

count = np.array([1200, 1000]); nobs = np.array([10_000, 10_000])
z, p = proportions_ztest(count, nobs)
lo, hi = confint_proportions_2indep(1200, 10_000, 1000, 10_000, method="wald")
print(f"conversion: variant {1200 / 10_000:.1%}, control {1000 / 10_000:.1%}, p = {p:.5f}")
print(f"95% interval for the lift: {lo * 100:.2f} to {hi * 100:.2f} percentage points")
print(f"as a relative lift:        {lo / 0.10:.1%} to {hi / 0.10:.1%} (control rate 10%)")
