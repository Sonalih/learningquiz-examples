# Python tutorial, lesson 3: Strings: f-strings, slicing and methods
# Example 1, try this change: Try to change a character.
# Learn it step by step on https://learningquiz.in

# expect-error: this version stops with an error on purpose, so you can see the message.

name, qty, price = "Ada", 3, 4.5
print(f"{name} bought {qty} x {price:.2f} = {qty * price:.2f}")

s = "Python"
print(s[1:4], s[:2], s[-3:], s[::-1])
s[0] = "J"

csv = " ada, grace ,linus "
parts = [p.strip() for p in csv.split(",")]
print(parts, "|".join(parts))
print(len("naïve café"), "naïve café".upper())
