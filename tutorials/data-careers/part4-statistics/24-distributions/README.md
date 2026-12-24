# Lesson 24: Probability and distributions with SciPy: normal, binomial and z-scores

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 3, Data Science**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part4-statistics/24-distributions
python ex1.py
python ex1_try_shade_p_score_85.py
python ex1_try_change_the_passing_mark.py
python code1.py
python code2.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
P(score <= 85): 0.9332
90th percentile: 82.82
z for 85: 1.5
P(exactly 4 opens): 0.2001
P(4 or fewer): 0.8497
[-1.19 -0.51 -0.17  0.43  1.45]
```

### `ex1_try_shade_p_score_85.py`: Shade P(score <= 85)

```
P(score <= 85): 0.9332
90th percentile: 82.82
z for 85: 1.5
P(exactly 4 opens): 0.2001
P(4 or fewer): 0.8497
[-1.19 -0.51 -0.17  0.43  1.45]
```

### `ex1_try_change_the_passing_mark.py`: Change the passing mark

```
P(score <= 60): 0.1587
90th percentile: 82.82
z for 85: 1.5
P(exactly 4 opens): 0.2001
P(4 or fewer): 0.8497
[-1.19 -0.51 -0.17  0.43  1.45]
```

### `code1.py`: Code sample 1

```
P(exactly 0 in an hour): 0.0183
P(exactly 4 in an hour): 0.1954
P(10 or more in an hour): 0.0081
mean and variance: 4.0 4.0
P(wait longer than 30 min): 0.1353
median wait (min): 10.4
```

### `code2.py`: Code sample 2

```
k  simulated  pmf
0 0.0303 0.0282
1 0.1215 0.1211
2 0.2305 0.2335
3 0.2692 0.2668
4 0.1986 0.2001
5 0.1032 0.1029
6 0.0365 0.0368
7 0.0092 0.009
```
