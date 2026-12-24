# Lesson 16: Features, train/test split and leakage

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 3, Data Science**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part3-data-science/16-features
python ex1.py
python ex1_try_leak_the_answer_into_a_feature.py
python ex1_try_hold_out_half.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
test accuracy: 0.84
```

### `ex1_try_leak_the_answer_into_a_feature.py`: Leak the answer into a feature

```
test accuracy: 1.0
```

### `ex1_try_hold_out_half.py`: Hold out half

```
test accuracy: 0.91
```
