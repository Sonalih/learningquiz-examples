# Data Careers with Python: examples

Every Python example from the **Data Careers with Python** tutorial on [learningquiz.in](https://learningquiz.in), one folder per lesson, with the output you should see. These are also the code behind the six **Nibbo Data Careers** videos.

## How to run

First-time setup (Python, download, virtual environment) is in the [main README](../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
pip install -r tutorials/data-careers/requirements.txt
cd tutorials/data-careers/part1-data-engineering/01-pipelines
python ex1.py
```

Run every example and check they pass: `python run_all.py data-careers` from the top folder.

In each lesson folder, `ex1.py` is the lesson's example and each `ex1_try_....py` is one of its "try this change" versions. `code1.py`, `code2.py` and so on are the other code samples in the lesson. Some versions stop with an error on purpose to show the message; their README says so.

The outputs in the READMEs come from the tutorial (Python 3.12, pandas 2). On other versions a few numbers can differ slightly; the README notes each known case.

## Videos

| Video | Lessons |
|---|---|
| Session 0, Python for Data | the [Python tutorial](../python) examples |
| Session 1, Data Engineering | 1 to 7 |
| Session 2, Data Analytics | 8 to 14, plus 23 and 26 |
| Session 3, Data Science | 15, 16, 17, 20, plus 24, 25 and 27 |
| Session 4, Machine Learning | 18, 19, 21, 22, plus 29, 30, 31 and 33 |
| Session 5, Recap | all, plus 28 and 32 |

## Lessons

| # | Lesson | Scripts | Video |
|---|---|---|---|
| 1 | [Data pipelines: sources, ETL vs ELT, batch vs streaming](part1-data-engineering/01-pipelines) | 4 | Session 1, Data Engineering |
| 2 | [Databases and SQL from Python with SQLAlchemy](part1-data-engineering/02-sqlalchemy) | 6 | Session 1, Data Engineering |
| 3 | [Data modelling: keys, relationships and normalisation](part1-data-engineering/03-data-modelling) | 1 | Session 1, Data Engineering |
| 4 | [Loading and cleaning data with pandas](part1-data-engineering/04-pandas-clean) | 7 | Session 1, Data Engineering |
| 5 | [File formats and storage: CSV, JSON, Parquet, lake and warehouse](part1-data-engineering/05-formats) | 6 | Session 1, Data Engineering |
| 6 | [Orchestrating with Airflow: DAGs, schedules, retries and idempotency](part1-data-engineering/06-airflow) | 6 | Session 1, Data Engineering |
| 7 | [Big data with PySpark: DataFrames, lazy evaluation and partitions](part1-data-engineering/07-pyspark) | 6 | Session 1, Data Engineering |
| 8 | [From business question to metric: KPIs, grain and definitions](part2-data-analytics/08-questions) | 3 | Session 2, Data Analytics |
| 9 | [Summarising with pandas: groupby, pivot_table and merge](part2-data-analytics/09-pandas-groupby) | 3 | Session 2, Data Analytics |
| 10 | [Dates and time series in pandas](part2-data-analytics/10-time-series) | 6 | Session 2, Data Analytics |
| 11 | [SQL for analysis: joins, aggregates and window functions](part2-data-analytics/11-sql) | 3 | Session 2, Data Analytics |
| 12 | [Charts with Matplotlib: choosing the right chart and keeping it honest](part2-data-analytics/12-charts) | 3 | Session 2, Data Analytics |
| 13 | [Dashboards and reports: BI tools, storytelling and data quality caveats](part2-data-analytics/13-dashboards) | 3 | Session 2, Data Analytics |
| 14 | [Personal data, privacy and fair reporting](part2-data-analytics/14-privacy-ethics) | 6 | Session 2, Data Analytics |
| 15 | [The data science workflow: framing the problem and a baseline](part3-data-science/15-workflow) | 3 | Session 3, Data Science |
| 16 | [Features, train/test split and leakage](part3-data-science/16-features) | 3 | Session 3, Data Science |
| 17 | [Missing data: drop it, fill it, or flag it](part3-data-science/17-missing-data) | 6 | Session 3, Data Science |
| 18 | [Regression and classification with scikit-learn](part3-data-science/18-models) | 3 | Session 4, Machine Learning |
| 19 | [Clustering with k-means: finding groups without labels](part3-data-science/19-clustering) | 3 | Session 4, Machine Learning |
| 20 | [Evaluating models: accuracy, precision, recall, F1, ROC-AUC, MAE and RMSE](part3-data-science/20-metrics) | 3 | Session 3, Data Science |
| 21 | [Overfitting, cross-validation, regularisation and tuning](part3-data-science/21-overfit) | 3 | Session 4, Machine Learning |
| 22 | [From notebook to production: saving models, drift and responsible use](part3-data-science/22-production) | 4 | Session 4, Machine Learning |
| 23 | [Descriptive statistics: mean, median, spread and outliers](part4-statistics/23-descriptive) | 6 | Session 2, Data Analytics |
| 24 | [Probability and distributions with SciPy: normal, binomial and z-scores](part4-statistics/24-distributions) | 5 | Session 3, Data Science |
| 25 | [Sampling, standard error, the central limit theorem and confidence intervals](part4-statistics/25-sampling) | 5 | Session 3, Data Science |
| 26 | [Hypothesis tests: t-test, p-values, chi-square and the two kinds of error](part4-statistics/26-hypothesis) | 7 | Session 2, Data Analytics |
| 27 | [Linear regression with statsmodels: coefficients, R-squared and residuals](part4-statistics/27-regression) | 7 | Session 3, Data Science |
| 28 | [A/B testing: sample size, power, multiple tests and correlation vs causation](part4-statistics/28-abtest) | 5 | Session 5, Recap |
| 29 | [Vectors and arrays in NumPy: broadcasting, dot product and norms](part5-maths/29-vectors) | 3 | Session 4, Machine Learning |
| 30 | [Matrices and linear algebra: matmul, inverse, solving equations and eigenvalues](part5-maths/30-matrices) | 3 | Session 4, Machine Learning |
| 31 | [Derivatives and gradient descent from scratch](part5-maths/31-calculus) | 3 | Session 4, Machine Learning |
| 32 | [Probability, combinatorics and Monte Carlo simulation](part5-maths/32-probability) | 3 | Session 5, Recap |
| 33 | [Least squares and PCA: SVD, eigenvectors and dimensionality reduction](part5-maths/33-pca) | 3 | Session 4, Machine Learning |

Lesson 3's code samples build on each other, so they are one script, `walkthrough.py`.
