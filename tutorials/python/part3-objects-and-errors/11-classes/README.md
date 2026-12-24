# Lesson 11: Classes, objects and self

From the **Python tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 0, Python for Data**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/python/part3-objects-and-errors/11-classes
python ex1.py
python ex1_try_sell_more_than_we_have.py
python ex1_try_forget_self.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
Tea: 3.50 EUR (10 left)
True Tea: 3.50 EUR (6 left)
False Jam: 4.00 EUR (0 left)
Tea: 3.50 USD (6 left)
```

### `ex1_try_sell_more_than_we_have.py`: Sell more than we have

```
Tea: 3.50 EUR (10 left)
False Tea: 3.50 EUR (10 left)
False Jam: 4.00 EUR (0 left)
Tea: 3.50 USD (10 left)
```

### `ex1_try_forget_self.py`: Forget self (stops with an error on purpose)

```
Tea: 3.50 EUR (10 left)
Traceback (most recent call last):
  File "ex1_try_forget_self.py", line 28, in <module>
    print(tea.sell(4), tea.label())
          ^^^^^^^^^^^
TypeError: Product.sell() takes 1 positional argument but 2 were given
```
