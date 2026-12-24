# Data Careers with Python, lesson 17: Missing data: drop it, fill it, or flag it
# Code sample 5 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline

rng = np.random.default_rng(0)
n = 1000
y = rng.binomial(1, 0.4, n)                      # 1 = the customer left
x1 = rng.normal(0, 1, n) + 0.6 * y               # a weak signal
income = rng.normal(50, 10, n)
income[rng.random(n) < np.where(y == 1, 0.6, 0.1)] = np.nan   # leavers skip the question more often
X = np.column_stack([x1, income])
print("share of income missing:", round(np.isnan(income).mean(), 3))

X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)
for flag in (False, True):
    model = make_pipeline(SimpleImputer(strategy="median", add_indicator=flag), LogisticRegression())
    model.fit(X_tr, y_tr)
    print("add_indicator =", flag, "-> test accuracy", round(model.score(X_te, y_te), 3))
