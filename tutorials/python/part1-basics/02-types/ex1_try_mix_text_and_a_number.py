# Python tutorial, lesson 2: Variables, dynamic typing and numbers
# Example 1, try this change: Mix text and a number.
# Learn it step by step on https://learningquiz.in

# expect-error: this version stops with an error on purpose, so you can see the message.

x = 5
print(x, type(x))
x = "five"
print(x, type(x))

print(2 ** 100)                       # no overflow
print(0.1 + 0.2, 0.1 + 0.2 == 0.3)    # floats are approximate
print(7 / 2, 7 // 2, 7 % 2)           # true division, floor division, remainder
print("7" + 1)
