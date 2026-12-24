# Data Careers with Python, lesson 17: Missing data: drop it, fill it, or flag it
# Code sample 6 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(0)
x = rng.normal(50, 10, 40)
x[::5] = np.nan
X = x.reshape(-1, 1)
X_tr, X_te = train_test_split(X, test_size=0.25, random_state=2)

imp = SimpleImputer(strategy="median").fit(X_tr)               # learns from the training rows only
print("median learned from train:", imp.statistics_.round(2))
print("median of ALL rows:       ", SimpleImputer(strategy="median").fit(X).statistics_.round(2))
print("test gaps filled with:    ", imp.transform(X_te)[np.isnan(X_te[:, 0])].ravel().round(2))
