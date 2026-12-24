# Lesson 1: Data pipelines: sources, ETL vs ELT, batch vs streaming

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 1, Data Engineering**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part1-data-engineering/01-pipelines
python ex1.py
python ex1_try_switch_to_elt_load_raw_first.py
python ex1_try_a_bad_price_handled.py
python code1.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
order_id,qty,unit_price,total
1001.0,2,9.5,19.0
1002.0,1,24.0,24.0
1004.0,4,3.25,13.0
```

### `ex1_try_switch_to_elt_load_raw_first.py`: Switch to ELT: load raw first

```
order_id,qty,unit_price
1001.0,2,9.5
1002.0,1,24.0
,3,5.0
1004.0,4,3.25
```

### `ex1_try_a_bad_price_handled.py`: A bad price, handled

```
order_id,qty,unit_price,total
1001.0,2,9.5,19.0
1002.0,1,24.0,24.0
1004.0,4,3.25,13.0
```

### `code1.py`: Code sample 1

```
missing: ['unit_price']
new:     ['price']
```
