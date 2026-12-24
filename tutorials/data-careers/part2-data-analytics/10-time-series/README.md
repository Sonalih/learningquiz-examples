# Lesson 10: Dates and time series in pandas

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 2, Data Analytics**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part2-data-analytics/10-time-series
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
default      : ['04 Mar 2025', '04 May 2025', '04 Nov 2025']
dayfirst=True: ['03 Apr 2025', '05 Apr 2025', '11 Apr 2025']
format given : ['03 Apr 2025', '05 Apr 2025', '11 Apr 2025']
```

### `code2.py`: Code sample 2

```
ValueError: time data "15/04/2025" doesn't match format "%m/%d/%Y"
['2025-03-04', nan]
['2025-04-03', '2025-04-15']
```

Note: Newer pandas adds `, at position 1` to the error message.

### `code3.py`: Code sample 3

```
2025-01-05    558
2025-01-12    807
2025-01-19    904
2025-01-26    998
2025-02-02    319
Freq: W-SUN, Name: sales, dtype: int64
2025-01-06      NaN
2025-01-07    114.1
2025-01-08    112.9
2025-01-28    147.1
Name: sales, dtype: float64
```

### `code4.py`: Code sample 4

```
[5, 7, 0, 0, 6]
[5.0, 7.0, nan, nan, 6.0]
```

### `code5.py`: Code sample 5

```
            sales  yesterday  change    pct
2025-03-03    100        NaN     NaN    NaN
2025-03-04    110      100.0    10.0  0.100
2025-03-05     99      110.0   -11.0 -0.100
2025-03-06    120       99.0    21.0  0.212
```

### `code6.py`: Code sample 6

```
[1, 2]
['02 Mar 05:00', '02 Mar 05:45', '02 Mar 06:40']
[3]
```
