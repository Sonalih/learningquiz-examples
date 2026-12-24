# Lesson 28: A/B testing: sample size, power, multiple tests and correlation vs causation

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 5, Recap**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part4-statistics/28-abtest
python ex1.py
python ex1_try_a_smaller_lift_needs_more_users.py
python ex1_try_a_stricter_correction.py
python code1.py
python code2.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
n per group: 3835
z=4.52, p=0.00001
[0.02 0.12 0.12 0.4  0.51] [ True False False False False]
```

### `ex1_try_a_smaller_lift_needs_more_users.py`: A smaller lift needs more users

```
n per group: 14745
z=4.52, p=0.00001
[0.02 0.12 0.12 0.4  0.51] [ True False False False False]
```

### `ex1_try_a_stricter_correction.py`: A stricter correction

```
n per group: 3835
z=4.52, p=0.00001
[0.02 0.15 0.2  1.   1.  ] [ True False False False False]
```

### `code1.py`: Code sample 1

```
conversion: variant 12.0%, control 10.0%, p = 0.00001
95% interval for the lift: 1.13 to 2.87 percentage points
as a relative lift:        11.3% to 28.7% (control rate 10%)
```

### `code2.py`: Code sample 2

```
split 10200 / 10200: p = 1.0000
split 10100 / 10300: p = 0.1614
split 9800 / 10600: p = 0.0000
```
