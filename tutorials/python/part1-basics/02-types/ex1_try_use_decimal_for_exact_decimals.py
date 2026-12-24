# Python tutorial, lesson 2: Variables, dynamic typing and numbers
# Example 1, try this change: Use Decimal for exact decimals.
# Learn it step by step on https://learningquiz.in

x = 5
print(x, type(x))
x = "five"
print(x, type(x))

print(2 ** 100)                       # no overflow
from decimal import Decimal
print(Decimal('0.1') + Decimal('0.2') == Decimal('0.3'))
print(7 / 2, 7 // 2, 7 % 2)           # true division, floor division, remainder
print(int("7") + 1)
