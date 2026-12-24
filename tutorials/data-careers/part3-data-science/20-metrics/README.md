# Lesson 20: Evaluating models: accuracy, precision, recall, F1, ROC-AUC, MAE and RMSE

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 3, Data Science**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part3-data-science/20-metrics
python ex1.py
python ex1_try_draw_the_roc_curve.py
python ex1_try_lower_the_threshold_to_0_2.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
[[706   2]
 [ 12  30]]
              precision    recall  f1-score   support

           0      0.983     0.997     0.990       708
           1      0.938     0.714     0.811        42

    accuracy                          0.981       750
   macro avg      0.960     0.856     0.900       750
weighted avg      0.981     0.981     0.980       750

ROC-AUC: 0.928
MAE: 1.6666666666666667
RMSE: 1.915
```

### `ex1_try_draw_the_roc_curve.py`: Draw the ROC curve

```
[[706   2]
 [ 12  30]]
              precision    recall  f1-score   support

           0      0.983     0.997     0.990       708
           1      0.938     0.714     0.811        42

    accuracy                          0.981       750
   macro avg      0.960     0.856     0.900       750
weighted avg      0.981     0.981     0.980       750

ROC-AUC: 0.928
MAE: 1.6666666666666667
RMSE: 1.915
```

### `ex1_try_lower_the_threshold_to_0_2.py`: Lower the threshold to 0.2

```
[[697  11]
 [  6  36]]
              precision    recall  f1-score   support

           0      0.991     0.984     0.988       708
           1      0.766     0.857     0.809        42

    accuracy                          0.977       750
   macro avg      0.879     0.921     0.898       750
weighted avg      0.979     0.977     0.978       750

ROC-AUC: 0.928
MAE: 1.6666666666666667
RMSE: 1.915
```
