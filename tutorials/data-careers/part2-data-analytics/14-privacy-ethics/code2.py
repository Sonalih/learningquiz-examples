# Data Careers with Python, lesson 14: Personal data, privacy and fair reporting
# Code sample 2 from the lesson.
# Learn it step by step on https://learningquiz.in

import pandas as pd

emails = pd.Series(["asha.rao@example.com", "ben.o@example.com", "chen.wu@example.org"])
masked = emails.str.replace(r"^(.)[^@]*", r"\1***", regex=True)
print(masked.tolist())
print("still unique:", masked.nunique() == emails.nunique())
