# Lesson 14: Personal data, privacy and fair reporting

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 2, Data Analytics**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part2-data-analytics/14-privacy-ethics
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
postcode  birth_year
AB1       1985          3
          1990          2
CD2       1992          6
EF3       1971          1
dtype: int64
people who are alone in their group: 1
```

### `code2.py`: Code sample 2

```
['a***@example.com', 'b***@example.com', 'c***@example.org']
still unique: True
```

### `code3.py`: Code sample 3

```
plain hash : f00fd4a89e84
salted hash: 3a5a5fb7ce78
guessed from plain hash : ['asha.rao@example.com']
guessed from salted hash: []
same input, same salt   : True
```

### `code4.py`: Code sample 4

```
          customers  avg_spend
postcode                      
AB1             5.0       30.0
CD2             6.0       85.0
EF3             NaN        NaN
```

### `code5.py`: Code sample 5

```
cutoff: 2024-06-30 | kept 3 of 4 -> ['b', 'c', 'd']
```

### `code6.py`: Code sample 6

```
relative change: 100%
rate before and after: 0.5% and 1.0%
change in points: 0.5
```
