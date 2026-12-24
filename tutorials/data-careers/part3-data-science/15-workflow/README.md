# Lesson 15: The data science workflow: framing the problem and a baseline

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 3, Data Science**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part3-data-science/15-workflow
python ex1.py
python ex1_try_a_stratified_baseline.py
python ex1_try_skip_the_scaler.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
baseline accuracy: 0.632
model accuracy:    0.982
```

### `ex1_try_a_stratified_baseline.py`: A stratified baseline

```
baseline accuracy: 0.535
model accuracy:    0.982
```

### `ex1_try_skip_the_scaler.py`: Skip the scaler

```
baseline accuracy: 0.632
model accuracy:    0.956
```

Note: Newer scikit-learn versions can give a slightly different model accuracy (for example 0.965 instead of 0.956).
