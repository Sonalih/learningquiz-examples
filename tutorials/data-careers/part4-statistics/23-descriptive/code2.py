# Data Careers with Python, lesson 23: Descriptive statistics: mean, median, spread and outliers
# Code sample 2 from the lesson.
# Learn it step by step on https://learningquiz.in

import numpy as np

rng = np.random.default_rng(5)
# Centre A: call lengths bunch around the average.
a = rng.normal(10, 5, 400)
# Centre B: half the calls are quick (about 5 min), half are long (about 15 min).
b = np.concatenate([rng.normal(5, 1, 200), rng.normal(15, 1, 200)])
b = (b - b.mean()) / b.std() * a.std() + a.mean()      # force the same mean and sd

for name, x in [("A", a), ("B", b)]:
    print(name, "mean", round(x.mean(), 2), "sd", round(x.std(), 2), "median", round(np.median(x), 2))
edges = np.arange(-6, 28, 4)
for name, x in [("A", a), ("B", b)]:
    counts, _ = np.histogram(x, bins=edges)
    print(name, " ".join(f"{c:3d}" for c in counts))
print("bins from -6 up in steps of 4")
