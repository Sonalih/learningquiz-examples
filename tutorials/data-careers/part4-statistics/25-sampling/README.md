# Lesson 25: Sampling, standard error, the central limit theorem and confidence intervals

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 3, Data Science**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part4-statistics/25-sampling
python ex1.py
python ex1_try_histogram_of_the_bootstrap_means.py
python ex1_try_a_bigger_sample.py
python code1.py
python code2.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
mean=29.33  SE=3.54
95% t-interval: (22.24, 36.42)
95% bootstrap: [22.56 36.51]
```

### `ex1_try_histogram_of_the_bootstrap_means.py`: Histogram of the bootstrap means

```
mean=29.33  SE=3.54
95% t-interval: (22.24, 36.42)
95% bootstrap: [22.56 36.51]
```

### `ex1_try_a_bigger_sample.py`: A bigger sample

```
mean=30.10  SE=1.21
95% t-interval: (27.74, 32.47)
95% bootstrap: [27.86 32.55]
```

### `code1.py`: Code sample 1

```
95% CI for the mean      : [29.  31.4]
middle 95% of deliveries : [19.8 39.5]
95% interval for the next: [19.4 41. ]
share of deliveries inside the CI: 0.21
```

### `code2.py`: Code sample 2

```
true average satisfaction : 5.99
pop-up survey replies     : 100166  average 7.18
random sample of 400      : 400       average 5.89
```
