# Lesson 27: Linear regression with statsmodels: coefficients, R-squared and residuals

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 3, Data Science**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part4-statistics/27-regression
python ex1.py
python ex1_try_plot_the_data_and_the_fitted_line.py
python ex1_try_much_noisier_salaries.py
python code1.py
python code2.py
python code3.py
python code4.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
const        38860.8
years_exp     3776.4
dtype: float64
const        0.0
years_exp    0.0
dtype: float64
R-squared: 0.826
                 0        1
const      37053.0  40669.0
years_exp   3461.0   4092.0
mean residual: -0.0  residual sd: 4692.0
```

Note: Depending on your NumPy version the mean residual prints as `0.0` or `-0.0`. Both mean zero.

### `ex1_try_plot_the_data_and_the_fitted_line.py`: Plot the data and the fitted line

```
const        38860.8
years_exp     3776.4
dtype: float64
const        0.0
years_exp    0.0
dtype: float64
R-squared: 0.826
                 0        1
const      37053.0  40669.0
years_exp   3461.0   4092.0
mean residual: -0.0  residual sd: 4692.0
```

Note: Depending on your NumPy version the mean residual prints as `0.0` or `-0.0`. Both mean zero.

### `ex1_try_much_noisier_salaries.py`: Much noisier salaries

```
const        35443.4
years_exp     4605.4
dtype: float64
const        0.0
years_exp    0.0
dtype: float64
R-squared: 0.307
                 0        1
const      28212.0  42675.0
years_exp   3343.0   5867.0
mean residual: -0.0  residual sd: 18766.0
```

Note: Depending on your NumPy version the mean residual prints as `0.0` or `-0.0`. Both mean zero.

### `code1.py`: Code sample 1

```
top 10%    test1 -> test2: 88.7 -> 78.6
bottom 10% test1 -> test2: 50.0 -> 59.2
everyone   test1 -> test2: 69.4 -> 68.9
```

### `code2.py`: Code sample 2

```
predicted salary at 5 years: 57743
95% CI for the AVERAGE at 5 years: 56891 to 58594
95% PI for ONE person at 5 years : 48374 to 67111
```

### `code3.py`: Code sample 3

```
{'const': 118.02, 'temp_c': 4.87, 'temp_f': -0.56}
standard errors: {'const': 131.68, 'temp_c': 7.43, 'temp_f': 4.12}
VIF: [900.2, 900.2]
same model on three random halves of the rows:
  temp_c=   5.34  temp_f=  -0.86  prediction at 20C/68F: 177.6
  temp_c=  13.89  temp_f=  -5.83  prediction at 20C/68F: 177.2
  temp_c=  10.17  temp_f=  -3.39  prediction at 20C/68F: 178.8
```

### `code4.py`: Code sample 4

```
Intercept         51059.0
C(team)[T.ops]   -11029.0
C(team)[T.web]    -6141.0
years              3108.0
dtype: float64
```
