# Lesson 19: Clustering with k-means: finding groups without labels

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 4, Machine Learning**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part3-data-science/19-clustering
python code1.py
python code2.py
python code3.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `code1.py`: Code sample 1

```
group sizes: [ 93 105 102]
centres:
[[-1.78  2.79]
 [ 0.87  4.44]
 [ 1.87  0.76]]
inertia: 536.4
new point goes to group 1
```

### `code2.py`: Code sample 2

```
k  inertia  silhouette
1   1924.5     -
2   1010.1     0.446
3   536.4     0.484
4   448.6     0.411
5   372.2     0.39
6   315.1     0.361
7   279.9     0.351
```

### `code3.py`: Code sample 3

```
match with truth, raw columns:    -0.004
match with truth, scaled columns: 0.941
```
