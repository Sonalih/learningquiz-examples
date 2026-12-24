# Lesson 7: Big data with PySpark: DataFrames, lazy evaluation and partitions

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 1, Data Engineering**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part1-data-engineering/07-pyspark
python ex1.py
python ex1_try_add_a_second_filter.py
python ex1_try_collect_twice.py
python ex2.py
python ex2_try_add_a_salt.py
python ex2_try_coalesce_against_repartition.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
transformations done, nothing has run yet
plan: filter -> group_sum
  running filter
  running group_sum
country  amount
     IN    75.0
     BR    60.0
     DE    40.0
```

### `ex1_try_add_a_second_filter.py`: Add a second filter

```
transformations done, nothing has run yet
plan: filter -> filter -> group_sum
  running filter
  running filter
  running group_sum
country  amount
     IN    75.0
     BR    60.0
     DE    25.0
```

### `ex1_try_collect_twice.py`: Collect twice

```
transformations done, nothing has run yet
plan: filter -> group_sum
  running filter
  running group_sum
country  amount
     IN    75.0
     BR    60.0
     DE    40.0
second action:
  running filter
  running group_sum
(3, 2)
```

### `ex2.py`: Original

```
partition 0:   460 rows  ###########
partition 1:   300 rows  #######
partition 2:     0 rows  
partition 3:     0 rows  
partition 4:  1200 rows  ##############################
partition 5:     0 rows  
partition 6:     0 rows  
partition 7:    40 rows  #
biggest vs average: 4.8 x
```

### `ex2_try_add_a_salt.py`: Add a salt

```
partition 0:   440 rows  ###########
partition 1:    80 rows  ##
partition 2:   460 rows  ###########
partition 3:    60 rows  #
partition 4:   420 rows  ##########
partition 5:    60 rows  #
partition 6:   420 rows  ##########
partition 7:    60 rows  #
biggest vs average: 1.8 x
```

### `ex2_try_coalesce_against_repartition.py`: coalesce against repartition

```
n=1  coalesce:    [240000]
     repartition: [240000]
n=2  coalesce:    [0, 240000]
     repartition: [120000, 120000]
n=3  coalesce:    [0, 0, 240000]
     repartition: [80000, 80000, 80000]
n=4  coalesce:    [0, 0, 0, 240000]
     repartition: [60000, 60000, 60000, 60000]
n=6  coalesce:    [0, 0, 0, 240000]
     repartition: [40000, 40000, 40000, 40000, 40000, 40000]
```
