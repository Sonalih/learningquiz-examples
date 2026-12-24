# Lesson 3: Data modelling: keys, relationships and normalisation

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 1, Data Engineering**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part1-data-engineering/03-data-modelling
python walkthrough.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `walkthrough.py`: All code samples, in order

```
7 rows
3 customers
4 copies of Maya's name, email and city
2 different cities for one customer
orders_flat  7 rows
customers    3 rows
products     3 rows
orders       6 rows
order_items  7 rows
[(1, 'Ines Cole', 'ines@example.com', 'Oslo'), (2, 'Maya Rao', 'maya@example.com', 'Pune'), (3, 'Tom Eze', 'tom@example.com', 'Leeds')]
[(1, '2025-03-01', 2), (2, '2025-03-02', 3), (3, '2025-03-04', 2), (4, '2025-03-05', 3), (5, '2025-03-07', 1), (6, '2025-03-09', 2)]
 order_id order_date customer_name   customer_email customer_city product_name  unit_price  qty
        1 2025-03-01      Maya Rao maya@example.com          Pune     Notebook         4.5    2
        1 2025-03-01      Maya Rao maya@example.com          Pune      Pen set         6.0    1
        2 2025-03-02       Tom Eze  tom@example.com         Leeds    Desk lamp        18.0    1
        3 2025-03-04      Maya Rao maya@example.com          Pune    Desk lamp        18.0    1
same rows as the messy table: True
rejected: FOREIGN KEY constraint failed
rejected: FOREIGN KEY constraint failed
rejected: UNIQUE constraint failed: order_items.order_id, order_items.product_id
6 orders, unchanged
accepted with checks off
orphans found by a LEFT JOIN: [(7, 99)]
IntegrityError
FOREIGN KEY constraint failed
1 order stored
[('Leeds', 40.5), ('Oslo', 18.0), ('Pune', 37.5)]
wide table still says: [('Leeds', 40.5), ('Oslo', 18.0), ('Pune', 37.5)]
after the rebuild:    [('Leeds', 78.0), ('Oslo', 18.0)]
```
