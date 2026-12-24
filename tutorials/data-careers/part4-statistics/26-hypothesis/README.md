# Lesson 26: Hypothesis tests: t-test, p-values, chi-square and the two kinds of error

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 2, Data Analytics**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part4-statistics/26-hypothesis
python ex1.py
python ex1_try_a_smaller_effect.py
python ex1_try_plot_both_groups.py
python code1.py
python code2.py
python code3.py
python code4.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
Welch t=-2.63, p=0.0093
one-sample p vs 100: 0.0005
Mann-Whitney p: 0.0264
chi2=4.60, p=0.0319, dof=1
```

### `ex1_try_a_smaller_effect.py`: A smaller effect

```
Welch t=0.30, p=0.7663
one-sample p vs 100: 0.888
Mann-Whitney p: 0.4853
chi2=4.60, p=0.0319, dof=1
```

### `ex1_try_plot_both_groups.py`: Plot both groups

```
Welch t=-2.63, p=0.0093
one-sample p vs 100: 0.0005
Mann-Whitney p: 0.0264
chi2=4.60, p=0.0319, dof=1
```

### `code1.py`: Code sample 1

```
A/A tests run               : 5000
p below 0.05 (false alarms) : 238 (4.8%)
p below 0.01                : 56 (1.1%)
p-values in fifths, 0 to 1  : [982, 1025, 990, 975, 1028]
```

### `code2.py`: Code sample 2

```
p-value: 4.9e-36
difference in means: 0.595
Cohen's d: 0.04
```

### `code3.py`: Code sample 3

```
p-value: 0.204 (not below 0.05)
observed difference: 11.1
95% interval for the difference: -6.7 to 28.9
```

### `code4.py`: Code sample 4

```
paired t-test       p = 0.0011
independent (wrong) p = 0.483
one-way ANOVA (3 groups) p = 0.0012
Kruskal-Wallis (ranks)   p = 0.0022
Fisher exact (small 2x2) p = 0.0698
chi-square 2x2, default correction p = 0.0319
chi-square 2x2, correction=False  p = 0.0231
```
