# Data Careers with Python, lesson 29: Vectors and arrays in NumPy: broadcasting, dot product and norms
# Example 1, try this change: Cosine against the angle.
# Learn it step by step on https://learningquiz.in

import numpy as np

a = np.array([1.0, 2.0, 3.0])
b = np.array([4.0, 5.0, 6.0])
print(a * b)                  # elementwise: [ 4. 10. 18.]
print(a @ b)                  # dot product: 32.0
print(np.linalg.norm([3, 4])) # 5.0

cos = a @ b / (np.linalg.norm(a) * np.linalg.norm(b))
print(round(cos, 4))          # close to 1: similar direction

X = np.array([[10, 20, 30], [40, 50, 60]])
print(X - X.mean(axis=0))     # broadcasting: centre each column
col = np.array([[1], [2], [3]])
row = np.array([10, 20, 30, 40])
print((col + row).shape)      # (3, 4)
import matplotlib.pyplot as plt
deg = np.arange(0, 181, 5)
plt.plot(deg, np.cos(np.radians(deg)))
plt.xlabel("angle between two vectors (degrees)")
plt.title("Cosine similarity"); plt.show()
