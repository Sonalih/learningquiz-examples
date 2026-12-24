# Data Careers with Python, lesson 22: From notebook to production: saving models, drift and responsible use
# Example 1, try this change: Inputs 5x too small (drift).
# Learn it step by step on https://learningquiz.in

import joblib
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_breast_cancer(return_X_y=True)
pipe = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(X, y)

joblib.dump(pipe, "cancer_model.joblib")       # saves scaler + model together

# Later, in a service: only load files you created or trust
loaded = joblib.load("cancer_model.joblib")
print(loaded.predict(X[-3:]), "on the real rows")
print(loaded.predict(X[-3:] * 0.2), "on inputs shrunk to a fifth: no error, just different answers")
