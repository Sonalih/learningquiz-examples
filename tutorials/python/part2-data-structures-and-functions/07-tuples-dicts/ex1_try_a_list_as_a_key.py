# Python tutorial, lesson 7: Tuples and dictionaries
# Example 1, try this change: A list as a key.
# Learn it step by step on https://learningquiz.in

# expect-error: this version stops with an error on purpose, so you can see the message.

point = (3, 4)
x, y = point
print(x, y, point[0])

ages = {"Ada": 36, "Bo": 29}
ages["Cy"] = 41
print(ages["Ada"], ages.get("Zed", "unknown"), "Bo" in ages)
for name, age in ages.items():
    print(f"{name} is {age}")

grid = {[0, 0]: "start"}

def min_max(values):
    return min(values), max(values)         # a tuple of two values
low, high = min_max([5, 2, 9])
print(low, high)
