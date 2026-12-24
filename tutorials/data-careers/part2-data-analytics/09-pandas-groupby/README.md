# Lesson 9: Summarising with pandas: groupby, pivot_table and merge

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 2, Data Analytics**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part2-data-analytics/09-pandas-groupby
python ex1.py
python ex1_try_plot_revenue_by_segment.py
python ex1_try_duplicate_customer_row.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
         orders  revenue  avg_order
segment                            
free          1     20.0  20.000000
pro           3    160.0  53.333333
segment  free   pro
region             
N         0.0  80.0
S        20.0  80.0
```

### `ex1_try_plot_revenue_by_segment.py`: Plot revenue by segment

```
         orders  revenue  avg_order
segment                            
free          1     20.0  20.000000
pro           3    160.0  53.333333
segment  free   pro
region             
N         0.0  80.0
S        20.0  80.0
```

### `ex1_try_duplicate_customer_row.py`: Duplicate customer row (stops with an error on purpose)

```
Traceback (most recent call last):
  File "ex1_try_duplicate_customer_row.py", line 15, in <module>
    merged = orders.merge(customers, on="customer_id", how="left", validate="m:1")
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/lib/python3.12/site-packages/pandas/core/frame.py", line 10805, in merge
    return merge(
           ^^^^^^
  File "/lib/python3.12/site-packages/pandas/core/reshape/merge.py", line 170, in merge
    op = _MergeOperation(
         ^^^^^^^^^^^^^^^^
  File "/lib/python3.12/site-packages/pandas/core/reshape/merge.py", line 813, in __init__
    self._validate_validate_kwd(validate)
  File "/lib/python3.12/site-packages/pandas/core/reshape/merge.py", line 1669, in _validate_validate_kwd
    raise MergeError(
pandas.errors.MergeError: Merge keys are not unique in right dataset; not a many-to-one merge
```
