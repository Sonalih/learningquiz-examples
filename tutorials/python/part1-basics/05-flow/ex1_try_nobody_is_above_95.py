# Python tutorial, lesson 5: Decisions and loops: if, for, while, enumerate and zip
# Example 1, try this change: Nobody is above 95.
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
    print(i, name, mark, grade(mark))
    if grade(mark) != "F":
        passed += 1
print("passed:", passed, "of", len(marks))

for m in marks:
    if m > 95:
        print("top mark found:", m)
        break
else:
    print("nobody above 90")
