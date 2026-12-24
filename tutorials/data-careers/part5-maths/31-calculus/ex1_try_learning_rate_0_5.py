# Data Careers with Python, lesson 31: Derivatives and gradient descent from scratch
# Example 1, try this change: Learning rate 0.5.
# Learn it step by step on https://learningquiz.in

def f(x):
    return (x - 3) ** 2

def slope(x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)   # finite difference

print(round(slope(1.0), 4))      # -4.0, matches 2 * (1 - 3)

def descend(lr, steps=50, x=0.0):
    for _ in range(steps):
        x = x - lr * slope(x)
    return x

print(round(descend(0.5), 4))    # lands on 3.0 at once
print(abs(descend(1.1)) > 1e3)   # True: lr too large, it diverges
