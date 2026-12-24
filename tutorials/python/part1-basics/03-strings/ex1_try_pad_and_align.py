# Python tutorial, lesson 3: Strings: f-strings, slicing and methods
# Example 1, try this change: Pad and align.
# Learn it step by step on https://learningquiz.in

name, qty, price = "Ada", 3, 4.5
print(f"[{name:>8}] [{qty:03d}] [{price:8.3f}]")

s = "Python"
print(s[1:4], s[:2], s[-3:], s[::-1])
print(s.upper(), s.replace("P", "J"), s)       # s itself never changes

csv = " ada, grace ,linus "
parts = [p.strip() for p in csv.split(",")]
print(parts, "|".join(parts))
print(len("naïve café"), "naïve café".upper())
