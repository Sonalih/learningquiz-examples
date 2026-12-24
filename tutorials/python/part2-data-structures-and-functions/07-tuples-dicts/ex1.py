# Python tutorial, lesson 7: Tuples and dictionaries
# Example 1, original version.
# Learn it step by step on https://learningquiz.in

point = (3, 4)
x, y = point
print(x, y, point[0])

ages = {"Ada": 36, "Bo": 29}
ages["Cy"] = 41
print(ages["Ada"], ages.get("Zed", "unknown"), "Bo" in ages)
for name, age in ages.items():
    print(f"{name} is {age}")

grid = {(0, 0): "start", (1, 2): "treasure"}
print(grid[(1, 2)])

def min_max(values):
    return min(values), max(values)         # a tuple of two values
low, high = min_max([5, 2, 9])
print(low, high)
