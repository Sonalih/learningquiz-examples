# Data Careers with Python, lesson 30: Matrices and linear algebra: matmul, inverse, solving equations and eigenvalues
# Example 1, try this change: Draw the two equations.
# Learn it step by step on https://learningquiz.in

import numpy as np

A = np.array([[2.0, 1.0], [1.0, 3.0]])
b = np.array([5.0, 10.0])
x = np.linalg.solve(A, b)
print(x)                          # [1. 3.]
print(np.allclose(A @ x, b))      # True
import matplotlib.pyplot as plt
xs = np.linspace(-1, 4, 50)
plt.plot(xs, 5 - 2 * xs, label="2x + y = 5")
plt.plot(xs, (10 - xs) / 3, label="x + 3y = 10")
plt.scatter(*x, color="k", zorder=3, label="solution")
plt.legend(); plt.title("Where the lines meet"); plt.show()

B = np.array([[0.0, 1.0], [1.0, 0.0]])
print(np.allclose(A @ B, B @ A))  # False: order matters
vals, vecs = np.linalg.eigh(A)    # A is symmetric
print(vals)                       # about [1.38 3.62]

S = np.array([[1.0, 2.0], [2.0, 4.0]])   # second row = 2 x first row
# On desktop NumPy, np.linalg.inv(S) raises LinAlgError here. The rank test below gives the same answer everywhere.
print(np.linalg.matrix_rank(S))           # 1, not 2: the rows are not independent, so no inverse exists
print(abs(np.linalg.det(S)) < 1e-12)       # True: the determinant is zero
