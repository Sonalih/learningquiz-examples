# Lesson 21: Overfitting, cross-validation, regularisation and tuning

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 4, Machine Learning**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part3-data-science/21-overfit
python ex1.py
python ex1_try_show_every_alpha_s_score.py
python ex1_try_plot_score_against_alpha.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
CV R^2 per fold: [0.475 0.539 0.497 0.542 0.578] mean: 0.526
best alpha: 10
test R^2: 0.331
```

### `ex1_try_show_every_alpha_s_score.py`: Show every alpha's score

```
CV R^2 per fold: [0.475 0.539 0.497 0.542 0.578] mean: 0.526
score for each alpha: [0.526 0.526 0.526 0.527 0.513]
best alpha: 10
test R^2: 0.331
```

### `ex1_try_plot_score_against_alpha.py`: Plot score against alpha

```
CV R^2 per fold: [0.475 0.539 0.497 0.542 0.578] mean: 0.526
best alpha: 10
test R^2: 0.331
```
