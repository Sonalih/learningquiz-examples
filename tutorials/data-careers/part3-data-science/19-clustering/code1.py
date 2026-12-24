# Data Careers with Python, lesson 19: Clustering with k-means: finding groups without labels
# Code sample 1 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs

X, _ = make_blobs(n_samples=300, centers=3, cluster_std=1.0, random_state=0)   # we throw the true labels away
km = KMeans(n_clusters=3, n_init=10, random_state=0).fit(X)
print("group sizes:", np.bincount(km.labels_))
print("centres:")
print(km.cluster_centers_.round(2))
print("inertia:", round(km.inertia_, 1))
print("new point goes to group", km.predict([[0.0, 3.0]])[0])
