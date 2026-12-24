# Data Careers with Python, lesson 14: Personal data, privacy and fair reporting
# Code sample 1 from the lesson.
# Learn it step by step on https://learningquiz.in

import pandas as pd

people = pd.DataFrame({
    "name": ["Ana", "Bo", "Cy", "Di", "Ed", "Flo", "Gus", "Hal", "Ivy", "Jo", "Kit", "Lee"],
    "postcode": ["AB1"] * 5 + ["CD2"] * 6 + ["EF3"],
    "birth_year": [1990, 1990, 1985, 1985, 1985, 1992, 1992, 1992, 1992, 1992, 1992, 1971],
    "spend": [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 500],
})
safe = people.drop(columns=["name"])          # no names any more
sizes = safe.groupby(["postcode", "birth_year"]).size()
print(sizes)
print("people who are alone in their group:", int((sizes == 1).sum()))
