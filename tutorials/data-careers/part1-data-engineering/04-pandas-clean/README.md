# Lesson 4: Loading and cleaning data with pandas

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 1, Data Engineering**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part1-data-engineering/04-pandas-clean
python ex1.py
python ex1_try_fill_missing_qty_with_0.py
python ex1_try_drop_rows_with_a_bad_price.py
python ex2.py
python ex2_try_chunks_of_4_rows.py
python ex2_try_keep_only_the_big_orders.py
python code1.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
order_id      1
order_date    0
qty           2
unit_price    0
country       0
dtype: int64
order_id             float64
order_date    datetime64[ns]
qty                    int64
unit_price           float64
country               object
dtype: object
   order_id order_date  qty  unit_price  country
0       1.0 2025-01-03    2         9.5    India
1       2.0 2025-01-04    1        24.0  Germany
4       4.0        NaT    3         NaN   Brazil
```

### `ex1_try_fill_missing_qty_with_0.py`: Fill missing qty with 0

```
order_id      1
order_date    0
qty           2
unit_price    0
country       0
dtype: int64
order_id             float64
order_date    datetime64[ns]
qty                    int64
unit_price           float64
country               object
dtype: object
   order_id order_date  qty  unit_price  country
0       1.0 2025-01-03    2         9.5    India
1       2.0 2025-01-04    0        24.0  Germany
4       4.0        NaT    3         NaN   Brazil
```

### `ex1_try_drop_rows_with_a_bad_price.py`: Drop rows with a bad price

```
order_id      1
order_date    0
qty           2
unit_price    0
country       0
dtype: int64
order_id             float64
order_date    datetime64[ns]
qty                    int64
unit_price           float64
country               object
dtype: object
   order_id order_date  qty  unit_price  country
0       1.0 2025-01-03    2         9.5    India
1       2.0 2025-01-04    1        24.0  Germany
```

### `ex2.py`: Original

```
chunk of 5 rows, running total 130
chunk of 5 rows, running total 285
chunk of 2 rows, running total 356
12 rows, total 356
```

### `ex2_try_chunks_of_4_rows.py`: Chunks of 4 rows

```
chunk of 4 rows, running total 90
chunk of 4 rows, running total 242
chunk of 4 rows, running total 356
12 rows, total 356
```

### `ex2_try_keep_only_the_big_orders.py`: Keep only the big orders

```
2 big orders
   order_id  amount
5         6      47
6         7      54
```

### `code1.py`: Code sample 1

```
str
datetime64[us]
[1, 2, 3]
```

Note: The tutorial shows the output of **pandas 3**. With pandas 2 (what `requirements.txt` installs) you see `object`, `datetime64[ns]` and `[99, 2, 3]` instead: that difference is the point of this sample.
