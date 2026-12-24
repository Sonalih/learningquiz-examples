# Data Careers with Python, lesson 19: Clustering with k-means: finding groups without labels
# Code sample 3 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(0)
truth = np.array([0] * 100 + [1] * 100)                    # two real kinds of customer
income = rng.normal(50000, 15000, 200)                     # big numbers, no link to the kinds
age = np.where(truth == 0, rng.normal(30, 3, 200), rng.normal(45, 3, 200))   # small numbers, the real signal
X = np.column_stack([income, age])

raw = KMeans(n_clusters=2, n_init=10, random_state=0).fit_predict(X)
scaled = KMeans(n_clusters=2, n_init=10, random_state=0).fit_predict(StandardScaler().fit_transform(X))
print("match with truth, raw columns:   ", round(adjusted_rand_score(truth, raw), 3))
print("match with truth, scaled columns:", round(adjusted_rand_score(truth, scaled), 3))
