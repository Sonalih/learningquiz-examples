# Data Careers with Python, lesson 11: SQL for analysis: joins, aggregates and window functions
# Example 1, try this change: Add the previous amount.
# Learn it step by step on https://learningquiz.in

import sqlite3, pandas as pd
con = sqlite3.connect(":memory:")
cust = pd.DataFrame({"customer_id": [1, 2, 3], "name": ["Asha", "Ben", "Chen"]})
orders = pd.DataFrame({"customer_id": [1, 1, 2], "amount": [50.0, 30.0, 20.0],
                       "order_date": ["2025-01-05", "2025-02-10", "2025-01-20"]})
cust.to_sql("customers", con, index=False)
orders.to_sql("orders", con, index=False)
query = """
SELECT c.name, o.order_date, o.amount,
       ROW_NUMBER() OVER (PARTITION BY c.customer_id ORDER BY o.order_date) AS order_no,
       LAG(o.amount) OVER (PARTITION BY c.customer_id ORDER BY o.order_date) AS prev_amount,
       SUM(o.amount) OVER (PARTITION BY c.customer_id ORDER BY o.order_date) AS running_total
FROM customers AS c
INNER JOIN orders AS o ON o.customer_id = c.customer_id
ORDER BY c.name, o.order_date"""
print(pd.read_sql(query, con))
