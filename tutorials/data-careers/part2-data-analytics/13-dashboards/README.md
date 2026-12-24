# Lesson 13: Dashboards and reports: BI tools, storytelling and data quality caveats

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 2, Data Analytics**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part2-data-analytics/13-dashboards
python ex1.py
python ex1_try_sum_before_cleaning_the_trap.py
python ex1_try_show_missing_amounts_per_column.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
orders: 4 | revenue: 125.0
revenue per known customer: 21.67
caveat: orders with no customer id: 1
caveat: duplicate rows removed: 1
caveat: orders with no amount (%): 25.0
```

### `ex1_try_sum_before_cleaning_the_trap.py`: Sum before cleaning (the trap)

```
orders: 4 | revenue: 150.0
revenue per known customer: 21.67
caveat: orders with no customer id: 1
caveat: duplicate rows removed: 1
caveat: orders with no amount (%): 25.0
```

### `ex1_try_show_missing_amounts_per_column.py`: Show missing amounts per column

```
orders: 4 | revenue: 125.0
revenue per known customer: 21.67
caveat: orders with no customer id: 1
caveat: duplicate rows removed: 1
{'order_id': 0, 'customer_id': 1, 'amount': 1}
caveat: orders with no amount (%): 25.0
```
