# Data Careers with Python, lesson 20: Evaluating models: accuracy, precision, recall, F1, ROC-AUC, MAE and RMSE
# Example 1, try this change: Lower the threshold to 0.2.
# Learn it step by step on https://learningquiz.in

from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (classification_report, confusion_matrix, mean_absolute_error,
                             root_mean_squared_error, roc_auc_score)
from sklearn.model_selection import train_test_split

X, y = make_classification(n_samples=3000, weights=[0.95, 0.05], flip_y=0.01, random_state=7)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, stratify=y, random_state=7)

clf = RandomForestClassifier(n_estimators=200, random_state=7).fit(X_tr, y_tr)
pred = (clf.predict_proba(X_te)[:, 1] >= 0.2).astype(int)
proba = clf.predict_proba(X_te)[:, 1]          # score for the positive class
print(confusion_matrix(y_te, pred))
print(classification_report(y_te, pred, digits=3))
print("ROC-AUC:", round(roc_auc_score(y_te, proba), 3))

print("MAE:", mean_absolute_error([3, 5, 8], [2, 6, 11]))
print("RMSE:", round(root_mean_squared_error([3, 5, 8], [2, 6, 11]), 3))   # needs scikit-learn 1.4+
