# Lesson 1: Running Python: indentation, comments and print

From the **Python tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 0, Python for Data**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/python/part1-basics/01-start
python ex1.py
python ex1_try_break_the_indentation.py
python ex1_try_fewer_items_no_discount.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
Hello, Ada
You get a discount
Total: 12.149999999999999
a-b-c!
```

### `ex1_try_break_the_indentation.py`: Break the indentation (stops with an error on purpose)

```
  File "ex1_try_break_the_indentation.py", line 15
    price = price * 0.9
                       ^
IndentationError: unindent does not match any outer indentation level
```

### `ex1_try_fewer_items_no_discount.py`: Fewer items, no discount

```
Hello, Ada
Total: 9.0
a-b-c!
```
