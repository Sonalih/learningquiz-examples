# Data Careers with Python, lesson 1: Data pipelines: sources, ETL vs ELT, batch vs streaming
# Code sample 1 from the lesson.
# Learn it step by step on https://learningquiz.in

import io
import pandas as pd

expected = {"order_id", "qty", "unit_price"}
today = pd.read_csv(io.StringIO("order_id,qty,price\n1001,2,9.5\n"))   # the source renamed a column
actual = set(today.columns)
print("missing:", sorted(expected - actual))
print("new:    ", sorted(actual - expected))
