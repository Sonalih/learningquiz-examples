# Lesson 11: SQL for analysis: joins, aggregates and window functions

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 2, Data Analytics**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part2-data-analytics/11-sql
python ex1.py
python ex1_try_add_the_previous_amount.py
python ex1_try_left_join_to_keep_chen.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
   name  order_date  amount  order_no  running_total
0  Asha  2025-01-05    50.0         1           50.0
1  Asha  2025-02-10    30.0         2           80.0
2   Ben  2025-01-20    20.0         1           20.0
```

### `ex1_try_add_the_previous_amount.py`: Add the previous amount

```
   name  order_date  amount  order_no  prev_amount  running_total
0  Asha  2025-01-05    50.0         1          NaN           50.0
1  Asha  2025-02-10    30.0         2         50.0           80.0
2   Ben  2025-01-20    20.0         1          NaN           20.0
```

### `ex1_try_left_join_to_keep_chen.py`: LEFT JOIN to keep Chen

```
   name  order_date  amount  order_no  running_total
0  Asha  2025-01-05    50.0         1           50.0
1  Asha  2025-02-10    30.0         2           80.0
2   Ben  2025-01-20    20.0         1           20.0
3  Chen        None     NaN         1            NaN
```
