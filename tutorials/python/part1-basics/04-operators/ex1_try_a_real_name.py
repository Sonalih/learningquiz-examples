# Python tutorial, lesson 4: Operators, truthiness and the == versus is trap
# Example 1, try this change: A real name.
# Learn it step by step on https://learningquiz.in

for value in [0, 1, "", "tea", [], [0], None]:
    print(repr(value), "is truthy" if value else "is falsy")

a = [1, 2]
b = [1, 2]
c = a
print(a == b, a is b, a is c)

x = 7
print(0 < x < 10, x // 2, x % 2, 2 ** 10)

name = "Ada"
print("hello", name or "guest")      # or returns an operand
print(None is None, 0 == False)
