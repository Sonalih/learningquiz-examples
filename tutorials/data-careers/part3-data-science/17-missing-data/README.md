# Lesson 17: Missing data: drop it, fill it, or flag it

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 3, Data Science**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part3-data-science/17-missing-data
python code1.py
python code2.py
python code3.py
python code4.py
python code5.py
python code6.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `code1.py`: Code sample 1

```
age       2
city      1
income    1
dtype: int64
share missing: {'age': 0.33, 'city': 0.17, 'income': 0.17}
rows with any gap: 4 of 6
```

### `code2.py`: Code sample 2

```
dropna():             (2, 3)
dropna(subset=age):   (4, 3)
dropna(thresh=2):     (6, 3)
```

### `code3.py`: Code sample 3

```
mean:   291.4
median: 48.5
[40.0, 42.0, 45.0, 47.0, 50.0, 52.0, 55.0, 2000.0, 48.5, 48.5]
```

### `code4.py`: Code sample 4

```
    age  age_missing
0  34.0            0
1  29.0            0
2  37.5            1
3  41.0            0
4  52.0            0
5  37.5            1
```

### `code5.py`: Code sample 5

```
share of income missing: 0.316
add_indicator = False -> test accuracy 0.613
add_indicator = True -> test accuracy 0.767
```

### `code6.py`: Code sample 6

```
median learned from train: [51.6]
median of ALL rows:        [48.69]
test gaps filled with:     [51.6 51.6]
```
