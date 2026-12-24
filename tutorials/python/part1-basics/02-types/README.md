# Lesson 2: Variables, dynamic typing and numbers

From the **Python tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 0, Python for Data**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/python/part1-basics/02-types
python ex1.py
python ex1_try_mix_text_and_a_number.py
python ex1_try_use_decimal_for_exact_decimals.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
5 <class 'int'>
five <class 'str'>
1267650600228229401496703205376
0.30000000000000004 False
3.5 3 1
8
```

### `ex1_try_mix_text_and_a_number.py`: Mix text and a number (stops with an error on purpose)

```
5 <class 'int'>
five <class 'str'>
1267650600228229401496703205376
0.30000000000000004 False
3.5 3 1
Traceback (most recent call last):
  File "ex1_try_mix_text_and_a_number.py", line 15, in <module>
    print("7" + 1)
          ~~~~^~~
TypeError: can only concatenate str (not "int") to str
```

### `ex1_try_use_decimal_for_exact_decimals.py`: Use Decimal for exact decimals

```
5 <class 'int'>
five <class 'str'>
1267650600228229401496703205376
True
3.5 3 1
8
```
