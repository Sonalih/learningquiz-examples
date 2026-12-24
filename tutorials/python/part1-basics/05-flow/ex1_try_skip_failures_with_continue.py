# Python tutorial, lesson 5: Decisions and loops: if, for, while, enumerate and zip
# Example 1, try this change: Skip failures with continue.
# Learn it step by step on https://learningquiz.in

marks = [82, 45, 67, 91, 38]
names = ["Ada", "Bo", "Cy", "Di", "Ed"]

def grade(mark):
    if mark >= 80:
        return "A"
    elif mark >= 60:
        return "B"
    elif mark >= 40:
        return "C"
    else:
        return "F"

passed = 0
for i, (name, mark) in enumerate(zip(names, marks), start=1):
    if grade(mark) == "F":
        continue
    print(i, name, mark, grade(mark))
    passed += 1
print("passed:", passed, "of", len(marks))

for m in marks:
    if m > 90:
        print("top mark found:", m)
        break
else:
    print("nobody above 90")
