# Lesson 13: Inheritance, super() and duck typing

From the **Python tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 0, Python for Data**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/python/part3-objects-and-errors/13-inherit
python ex1.py
python ex1_try_forget_super_init.py
python ex1_try_call_a_missing_method.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
Tea costs 3.50
Moonlight costs 9.99, by Ada Rowe
A surprise
True False
['Book', 'Product', 'object']
```

### `ex1_try_forget_super_init.py`: Forget super().__init__ (stops with an error on purpose)

```
Tea costs 3.50
Traceback (most recent call last):
  File "ex1_try_forget_super_init.py", line 31, in <module>
    print(item.describe())
          ^^^^^^^^^^^^^^^
  File "ex1_try_forget_super_init.py", line 21, in describe
    return super().describe() + f", by {self.author}"
           ^^^^^^^^^^^^^^^^^^
  File "ex1_try_forget_super_init.py", line 13, in describe
    return f"{self.name} costs {self.price:.2f}"
              ^^^^^^^^^
AttributeError: 'Book' object has no attribute 'name'
```

### `ex1_try_call_a_missing_method.py`: Call a missing method (stops with an error on purpose)

```
Traceback (most recent call last):
  File "ex1_try_call_a_missing_method.py", line 30, in <module>
    items_extra[0].describe()
    ^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'object' object has no attribute 'describe'
```
