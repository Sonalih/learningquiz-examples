# Data Careers with Python, lesson 33: Least squares and PCA: SVD, eigenvectors and dimensionality reduction
# Example 1, try this change: Plot the first two columns.
# Learn it step by step on https://learningquiz.in

import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
# Least squares: y = 2x + 1 with a little noise
x = np.array([0.0, 1.0, 2.0, 3.0, 4.0])
y = np.array([1.1, 2.9, 5.0, 7.1, 8.9])
X = np.column_stack([x, np.ones_like(x)])    # slope column + intercept column
w, *_ = np.linalg.lstsq(X, y, rcond=None)
print(np.round(w, 2))                        # about [1.98 1.04]
rng = np.random.default_rng(0)
a = rng.normal(size=200)
data = np.column_stack([a, 2 * a + rng.normal(scale=0.3, size=200), rng.normal(size=200)])
scaled = StandardScaler().fit_transform(data)
pca = PCA().fit(scaled)
print(np.round(pca.explained_variance_ratio_, 2))   # about [0.67 0.33 0.]
_, s, Vt = np.linalg.svd(scaled, full_matrices=False)
print(np.allclose(s**2 / (len(scaled) - 1), pca.explained_variance_))   # True
import matplotlib.pyplot as plt
plt.scatter(scaled[:, 0], scaled[:, 1], s=12, alpha=0.6)
plt.xlabel("column 1"); plt.ylabel("column 2")
plt.title("Two correlated columns: PCA finds the long axis"); plt.show()
