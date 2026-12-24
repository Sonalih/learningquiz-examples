# Data Careers with Python, lesson 7: Big data with PySpark: DataFrames, lazy evaluation and partitions
# Example 1, try this change: Collect twice.
# Learn it step by step on https://learningquiz.in

import pandas as pd

class LazyFrame:
    """A tiny model of Spark's lazy evaluation: transformations only record a plan, an action runs it."""
    def __init__(self, df, plan=()):
        self.df, self.plan = df, tuple(plan)
    def filter(self, fn):
        return LazyFrame(self.df, self.plan + (("filter", fn),))
    def group_sum(self, key, col):
        return LazyFrame(self.df, self.plan + (("group_sum", (key, col)),))
    def explain(self):
        print("plan:", " -> ".join(step[0] for step in self.plan) or "(nothing yet)")
    def collect(self):                               # the ACTION: only now does any work happen
        out = self.df
        for kind, arg in self.plan:
            print("  running", kind)
            if kind == "filter":
                out = out[arg(out)]
            else:
                out = out.groupby(arg[0], as_index=False)[arg[1]].sum()
        return out

orders = LazyFrame(pd.DataFrame({
    "country": ["IN", "DE", "IN", "BR", "DE", "IN"],
    "status": ["paid", "paid", "refunded", "paid", "paid", "paid"],
    "amount": [40.0, 25.0, 10.0, 60.0, 15.0, 35.0]}))

revenue = orders.filter(lambda d: d["status"] == "paid").group_sum("country", "amount")
print("transformations done, nothing has run yet")
revenue.explain()
print(revenue.collect().sort_values("amount", ascending=False).to_string(index=False))
print("second action:")
print(revenue.collect().shape)
