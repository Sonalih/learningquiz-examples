# Lesson 23: Descriptive statistics: mean, median, spread and outliers

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 2, Data Analytics**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part4-statistics/23-descriptive
python ex1.py
python ex1_try_draw_the_histogram.py
python ex1_try_remove_the_outlier.py
python code1.py
python code2.py
python code3.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
count       100.0
mean      55018.0
std       35222.0
min       35733.0
25%       48951.0
50%       52184.0
75%       55332.0
max      400000.0
dtype: float64
mean 55018 median 52184
std (ddof=1): 35222 NumPy default (ddof=0): 35046
outliers: [35733.0, 38495.0, 400000.0]
skew: 9.68
```

### `ex1_try_draw_the_histogram.py`: Draw the histogram

```
count       100.0
mean      55018.0
std       35222.0
min       35733.0
25%       48951.0
50%       52184.0
75%       55332.0
max      400000.0
dtype: float64
mean 55018 median 52184
std (ddof=1): 35222 NumPy default (ddof=0): 35046
outliers: [35733.0, 38495.0, 400000.0]
skew: 9.68
```

### `ex1_try_remove_the_outlier.py`: Remove the outlier

```
count       99.0
mean     51534.0
std       5155.0
min      35733.0
25%      48939.0
50%      52171.0
75%      55045.0
max      64707.0
dtype: float64
mean 51534 median 52171
std (ddof=1): 5155 NumPy default (ddof=0): 5129
outliers: [35733.0, 64707.0, 64257.0, 38495.0]
skew: -0.4
```

### `code1.py`: Code sample 1

```
mean    55018
median  52184
trimmed mean (10% each end): 51856
std     35222
MAD     3245  (scaled MAD 4811 )
IQR     6381
```

### `code2.py`: Code sample 2

```
A mean 9.74 sd 4.82 median 9.67
B mean 9.74 sd 4.82 median 9.37
A   3  15  72 127 104  57  19   3
B   0   1 169  30  67 133   0   0
bins from -6 up in steps of 4
```

### `code3.py`: Code sample 3

```
shop
North    4.33
South    2.50
Name: rating, dtype: float64
mean of the shop means: 3.42
mean of all ratings   : 3.88
```
