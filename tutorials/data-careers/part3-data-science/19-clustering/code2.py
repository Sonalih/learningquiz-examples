# Data Careers with Python, lesson 19: Clustering with k-means: finding groups without labels
# Code sample 2 from the lesson.
# Learn it step by step on https://learningquiz.in

from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
from sklearn.metrics import silhouette_score

X, _ = make_blobs(n_samples=300, centers=3, cluster_std=1.0, random_state=0)
print("k  inertia  silhouette")
for k in range(1, 8):
    km = KMeans(n_clusters=k, n_init=10, random_state=0).fit(X)
    sil = "-" if k == 1 else round(silhouette_score(X, km.labels_), 3)   # needs at least 2 groups
    print(k, " ", round(km.inertia_, 1), "   ", sil)
