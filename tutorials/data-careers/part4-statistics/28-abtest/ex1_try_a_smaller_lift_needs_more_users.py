# Data Careers with Python, lesson 28: A/B testing: sample size, power, multiple tests and correlation vs causation
# Example 1, try this change: A smaller lift needs more users.
# Learn it step by step on https://learningquiz.in

import numpy as np
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportions_ztest, proportion_effectsize
from statsmodels.stats.multitest import multipletests

# Sample size per group to detect 10% -> 12% conversion
effect = proportion_effectsize(0.11, 0.10)
n = NormalIndPower().solve_power(effect_size=effect, alpha=0.05, power=0.8, alternative="two-sided")
print("n per group:", int(np.ceil(n)))

# Analyse: 10,000 users per arm
count = np.array([1200, 1000])
nobs = np.array([10_000, 10_000])
z, p = proportions_ztest(count, nobs)
print(f"z={z:.2f}, p={p:.5f}")

# Five metrics tested at once: correct the p-values
raw = [0.004, 0.03, 0.04, 0.20, 0.51]
reject, adj, _, _ = multipletests(raw, alpha=0.05, method="holm")
print(adj.round(3), reject)
