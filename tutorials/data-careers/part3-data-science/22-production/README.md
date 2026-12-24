# Lesson 22: From notebook to production: saving models, drift and responsible use

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 4, Machine Learning**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part3-data-science/22-production
python ex1.py
python ex1_try_how_big_is_the_file.py
python ex1_try_predict_on_the_last_3_rows.py
python ex1_try_inputs_5x_too_small_drift.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
[0 0 0] [[1. 0.]]
```

### `ex1_try_how_big_is_the_file.py`: How big is the file?

```
True - the file exists and is not empty
[0 0 0] [[1. 0.]]
```

### `ex1_try_predict_on_the_last_3_rows.py`: Predict on the last 3 rows

```
[0 0 1] [[0. 1.]]
```

### `ex1_try_inputs_5x_too_small_drift.py`: Inputs 5x too small (drift)

```
[0 0 1] on the real rows
[1 1 1] on inputs shrunk to a fifth: no error, just different answers
```
