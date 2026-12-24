# Data Careers with Python, lesson 13: Dashboards and reports: BI tools, storytelling and data quality caveats
# Example 1, try this change: Show missing amounts per column.
# Learn it step by step on https://learningquiz.in

import pandas as pd

orders = pd.DataFrame({
    "order_id": [1, 2, 2, 3, 4],
    "customer_id": [1, 2, 2, None, 3],
    "amount": [40.0, 25.0, 25.0, 60.0, None],
})
clean = orders.drop_duplicates("order_id")  # order 2 was loaded twice
revenue = clean["amount"].sum()
known = clean.dropna(subset=["customer_id"])  # orders we can tie to a customer
print("orders:", clean["order_id"].nunique(), "| revenue:", revenue)
print("revenue per known customer:", round(known["amount"].sum() / known["customer_id"].nunique(), 2))
print("caveat: orders with no customer id:", int(clean["customer_id"].isna().sum()))
print("caveat: duplicate rows removed:", len(orders) - len(clean))
print(clean.isna().sum().to_dict())
print("caveat: orders with no amount (%):", round(clean["amount"].isna().mean() * 100, 1))
