# Data Careers with Python, lesson 9: Summarising with pandas: groupby, pivot_table and merge
# Example 1, try this change: Plot revenue by segment.
# Learn it step by step on https://learningquiz.in

import pandas as pd

orders = pd.DataFrame({
    "order_id": [1, 2, 3, 4], "customer_id": [1, 2, 1, 3],
    "region": ["N", "S", "N", "S"], "amount": [50.0, 20.0, 30.0, 80.0],
})
customers = pd.DataFrame({"customer_id": [1, 2, 3], "segment": ["pro", "free", "pro"]})

merged = orders.merge(customers, on="customer_id", how="left", validate="m:1")
summary = merged.groupby("segment").agg(
    orders=("order_id", "count"), revenue=("amount", "sum"), avg_order=("amount", "mean"))
grid = merged.pivot_table(values="amount", index="region", columns="segment",
                          aggfunc="sum", fill_value=0)
print(summary)
import matplotlib.pyplot as plt
summary["revenue"].plot(kind="bar", title="Revenue by segment")
plt.show()
print(grid)
