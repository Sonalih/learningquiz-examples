# Data Careers with Python, lesson 16: Features, train/test split and leakage
# Example 1, try this change: Leak the answer into a feature.
# Learn it step by step on https://learningquiz.in

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

rng = np.random.default_rng(0)
age = rng.integers(20, 60, 200)
city = rng.choice(["Pune", "Delhi", "Mumbai"], 200)
bought = ((age + rng.normal(0, 8, 200)) > 40).astype(int)   # older people buy more, with noise
df = pd.DataFrame({"age": age, "city": city, "bought": bought})
df["spent"] = df["bought"] * 50          # known only AFTER buying
X, y = df[["age", "city", "spent"]], df["bought"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=0)
prep = ColumnTransformer([("num", StandardScaler(), ["age", "spent"]),
                          ("cat", OneHotEncoder(handle_unknown="ignore"), ["city"])])
pipe = Pipeline([("prep", prep), ("clf", LogisticRegression())])
pipe.fit(X_train, y_train)          # scaler and encoder learn from training rows only
print("test accuracy:", round(pipe.score(X_test, y_test), 3))
