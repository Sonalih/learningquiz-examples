# Data Careers with Python, lesson 32: Probability, combinatorics and Monte Carlo simulation
# Example 1, try this change: Only 1,000 rolls.
# Learn it step by step on https://learningquiz.in

import math
from itertools import combinations
import numpy as np

print(math.comb(5, 2), math.perm(5, 2))      # 10 20
print(len(list(combinations("ABCDE", 2))))   # 10, matches comb

# Monte Carlo: chance that two dice sum to 7 (exact answer 6/36 = 1/6)
rng = np.random.default_rng(42)
n = 1_000
rolls = rng.integers(1, 7, size=(n, 2))      # values 1..6
est = (rolls.sum(axis=1) == 7).mean()
print(round(est, 3), round(1 / 6, 3))        # both near 0.167
print("typical error:", round(math.sqrt(est * (1 - est) / n), 4))
