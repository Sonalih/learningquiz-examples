# Lesson 14: Exceptions: try, except, else, finally and raise

From the **Python tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 0, Python for Data**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/python/part3-objects-and-errors/14-exceptions
python ex1.py
python ex1_try_remove_the_handler.py
python ex1_try_divide_by_zero.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original (stops with an error on purpose)

```
parsed 42
done with '42'
not a number: '4x2' - invalid literal for int() with base 10: '4x2'
done with '4x2'
order failed: only 2 tea left
Traceback (most recent call last):
  File "ex1.py", line 35, in <module>
    print(stock["jam"])
          ~~~~~^^^^^^^
KeyError: 'jam'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "ex1.py", line 37, in <module>
    raise OutOfStock("no jam") from err
OutOfStock: no jam
```

### `ex1_try_remove_the_handler.py`: Remove the handler (stops with an error on purpose)

```
parsed 42
done with '42'
done with '4x2'
Traceback (most recent call last):
  File "ex1_try_remove_the_handler.py", line 24, in <module>
    to_number("4x2")
  File "ex1_try_remove_the_handler.py", line 13, in to_number
    value = int(text)
            ^^^^^^^^^
ValueError: invalid literal for int() with base 10: '4x2'
```

### `ex1_try_divide_by_zero.py`: Divide by zero (stops with an error on purpose)

```
parsed 42
done with '42'
Traceback (most recent call last):
  File "ex1_try_divide_by_zero.py", line 25, in <module>
    print(1 / 0)
          ~~^~~
ZeroDivisionError: division by zero
```
