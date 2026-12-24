# Lesson 6: Orchestrating with Airflow: DAGs, schedules, retries and idempotency

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 1, Data Engineering**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part1-data-engineering/06-airflow
python ex1.py
python ex1_try_append_instead_of_replace.py
python ex1_try_the_api_fails_5_times.py
python ex2.py
python ex2_try_replace_the_day_in_one_transaction.py
python ex2_try_upsert_on_a_key.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
extract: attempt 1 failed (source API timed out)
extract: ok on attempt 2
  load: replaced 2025-01-15 with rows from /data/raw/sales_2025-01-15.csv
load: ok on attempt 1
extract: ok on attempt 1
  load: replaced 2025-01-15 with rows from /data/raw/sales_2025-01-15.csv
load: ok on attempt 1
warehouse: {'2025-01-15': 'rows from /data/raw/sales_2025-01-15.csv'} | load ran 2 times
```

### `ex1_try_append_instead_of_replace.py`: Append instead of replace

```
extract: attempt 1 failed (source API timed out)
extract: ok on attempt 2
  load: appended rows from /data/raw/sales_2025-01-15.csv
load: ok on attempt 1
extract: ok on attempt 1
  load: appended rows from /data/raw/sales_2025-01-15.csv
load: ok on attempt 1
warehouse: {'2025-01-15': ['/data/raw/sales_2025-01-15.csv', '/data/raw/sales_2025-01-15.csv']} | load ran 2 times
```

### `ex1_try_the_api_fails_5_times.py`: The API fails 5 times (stops with an error on purpose)

```
extract: attempt 1 failed (source API timed out)
extract: attempt 2 failed (source API timed out)
extract: attempt 3 failed (source API timed out)
extract: attempt 4 failed (source API timed out)
Traceback (most recent call last):
  File "ex1_try_the_api_fails_5_times.py", line 43, in <module>
    run_dag("2025-01-15")
  File "ex1_try_the_api_fails_5_times.py", line 32, in run_dag
    results[task] = extract(ds)
                    ^^^^^^^^^^^
  File "ex1_try_the_api_fails_5_times.py", line 16, in extract
    raise ConnectionError("source API timed out")
ConnectionError: source API timed out
```

### `ex2.py`: Original

```
after run 1: 5 rows, revenue 470.5
after run 2: 10 rows, revenue 941.0
```

### `ex2_try_replace_the_day_in_one_transaction.py`: Replace the day in one transaction

```
after run 1:        5 rows, revenue 470.5
crash: worker died
after the crash:    5 rows, revenue 470.5 (rolled back, nothing changed)
after the retry:    5 rows, revenue 470.5
Nov 5 untouched:    2 rows, revenue 159.5
```

### `ex2_try_upsert_on_a_key.py`: Upsert on a key

```
after run 1: 5 rows, revenue 470.5
after run 2: 5 rows, revenue 470.5
after a fix: 5 rows, revenue 475.0 (o3 updated in place)
```
