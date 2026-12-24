# Data Careers with Python, lesson 1: Data pipelines: sources, ETL vs ELT, batch vs streaming
# Example 1, try this change: A bad price, handled.
# Learn it step by step on https://learningquiz.in

import io
import pandas as pd

RAW = """order_id,qty,unit_price
1001,2,9.50
1002,1,24.00
,3,5.00
1004,4,3.25
1005,2,oops
"""

def extract(source):
    return pd.read_csv(source)                     # E: read from the source

def transform(df):
    df = df.dropna(subset=["order_id"]).copy()     # T: clean and reshape
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")   # "oops" becomes NaN
    df = df.dropna(subset=["unit_price"])
    df["total"] = df["qty"] * df["unit_price"]
    return df

def load(df, sink):
    df.to_csv(sink, index=False)                   # L: write to the destination

def run(src, dst):
    load(transform(extract(src)), dst)

out = io.StringIO()                                # a file in memory, so the sample runs anywhere
run(io.StringIO(RAW), out)
print(out.getvalue())
