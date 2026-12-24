# Lesson 18: Regression and classification with scikit-learn

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 4, Machine Learning**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part3-data-science/18-models
python ex1.py
python ex1_try_only_3_trees.py
python ex1_try_probabilities_for_3_rows.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
R^2 on test: 0.438
accuracy: 0.956
probabilities for first row: [[0. 1.]]
```

### `ex1_try_only_3_trees.py`: Only 3 trees

```
R^2 on test: 0.438
accuracy: 0.947
probabilities for first row: [[0. 1.]]
```

### `ex1_try_probabilities_for_3_rows.py`: Probabilities for 3 rows

```
R^2 on test: 0.438
accuracy: 0.956
probabilities for first 3 rows:
[[0.   1.  ]
 [1.   0.  ]
 [0.04 0.96]]
```
