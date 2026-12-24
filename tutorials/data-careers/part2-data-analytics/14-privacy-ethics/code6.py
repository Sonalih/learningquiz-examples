# Data Careers with Python, lesson 14: Personal data, privacy and fair reporting
# Code sample 6 from the lesson.
# Learn it step by step on https://learningquiz.in

before, after, customers = 2, 4, 400
print("relative change:", f"{(after - before) / before:.0%}")
print("rate before and after:", f"{before / customers:.1%}", "and", f"{after / customers:.1%}")
print("change in points:", round((after - before) / customers * 100, 1))
