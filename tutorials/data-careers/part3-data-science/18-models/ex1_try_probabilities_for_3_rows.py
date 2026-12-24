# Data Careers with Python, lesson 18: Regression and classification with scikit-learn
# Example 1, try this change: Probabilities for 3 rows.
# Learn it step by step on https://learningquiz.in

from sklearn.datasets import load_diabetes, load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# Regression: predict a disease-progression score (a number)
X, y = load_diabetes(return_X_y=True)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=1)
reg = LinearRegression().fit(X_tr, y_tr)
print("R^2 on test:", round(reg.score(X_te, y_te), 3))

# Classification: predict benign (1) or malignant (0)
X, y = load_breast_cancer(return_X_y=True)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, stratify=y, random_state=1)
clf = RandomForestClassifier(n_estimators=100, random_state=1).fit(X_tr, y_tr)
print("accuracy:", round(clf.score(X_te, y_te), 3))
print("probabilities for first 3 rows:")
print(clf.predict_proba(X_te[:3]).round(2))
