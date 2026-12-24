# Lesson 9: Functions: arguments, defaults and the mutable default trap

From the **Python tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 0, Python for Data**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/python/part2-data-structures-and-functions/09-functions
python ex1.py
python ex1_try_a_function_without_return.py
python ex1_try_forget_a_required_argument.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
10.0 30.0 36.0
[1, 2] [1, 2]
[1] [2]
(1, 2) {'color': 'red'}
['fig', 'pear', 'banana']
```

### `ex1_try_a_function_without_return.py`: A function without return

```
10.0 30.0 36.0
[1, 2] [1, 2]
[1] [2]
(1, 2) {'color': 'red'}
hi Ada
None
```

### `ex1_try_forget_a_required_argument.py`: Forget a required argument (stops with an error on purpose)

```
Traceback (most recent call last):
  File "ex1_try_forget_a_required_argument.py", line 11, in <module>
    print(total())
          ^^^^^^^
TypeError: total() missing 1 required positional argument: 'price'
```
