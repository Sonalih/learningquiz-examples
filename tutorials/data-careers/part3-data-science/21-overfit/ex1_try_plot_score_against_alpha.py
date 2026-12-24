# Data Careers with Python, lesson 21: Overfitting, cross-validation, regularisation and tuning
# Example 1, try this change: Plot score against alpha.
# Learn it step by step on https://learningquiz.in

from sklearn.datasets import load_diabetes
from sklearn.linear_model import Ridge
from sklearn.model_selection import GridSearchCV, cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_diabetes(return_X_y=True)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=0)

pipe = make_pipeline(StandardScaler(), Ridge())
scores = cross_val_score(pipe, X_tr, y_tr, cv=5, scoring="r2")
print("CV R^2 per fold:", scores.round(3), "mean:", round(scores.mean(), 3))

grid = GridSearchCV(pipe, {"ridge__alpha": [0.01, 0.1, 1, 10, 100]}, cv=5, scoring="r2")
grid.fit(X_tr, y_tr)                       # search uses training data only
print("best alpha:", grid.best_params_["ridge__alpha"])
import matplotlib.pyplot as plt
plt.semilogx([0.01, 0.1, 1, 10, 100], grid.cv_results_["mean_test_score"], marker="o")
plt.xlabel("alpha (more regularisation to the right)"); plt.ylabel("cross-validated R^2")
plt.title("Choosing alpha"); plt.show()
print("test R^2:", round(grid.score(X_te, y_te), 3))
