# Lesson 10: Scope, closures and lambda

From the **Python tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 0, Python for Data**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/python/part2-data-structures-and-functions/10-scope-lambda
python ex1.py
python ex1_try_assign_to_a_global_by_accident.py
python ex1_try_sort_by_name_longest_first.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
120.0
15 11
1 2 3
[('Bo', 29), ('Ada', 36), ('Cy', 41)]
```

### `ex1_try_assign_to_a_global_by_accident.py`: Assign to a global by accident (stops with an error on purpose)

```
Traceback (most recent call last):
  File "ex1_try_assign_to_a_global_by_accident.py", line 12, in <module>
    print(price_with_tax(100))
          ^^^^^^^^^^^^^^^^^^^
  File "ex1_try_assign_to_a_global_by_accident.py", line 10, in price_with_tax
    rate = rate + 0.1
           ^^^^
UnboundLocalError: cannot access local variable 'rate' where it is not associated with a value
```

### `ex1_try_sort_by_name_longest_first.py`: Sort by name, longest first

```
120.0
15 11
1 2 3
[('Cy', 41), ('Bo', 29), ('Ada', 36)]
```
