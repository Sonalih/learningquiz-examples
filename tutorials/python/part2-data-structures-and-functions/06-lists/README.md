# Lesson 6: Lists: ordered, changeable and shared

From the **Python tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 0, Python for Data**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/python/part2-data-structures-and-functions/06-lists
python ex1.py
python ex1_try_remove_while_looking.py
python ex1_try_index_out_of_range.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
['bread', 'tea', 'jam', 'honey'] bread honey ['tea', 'jam']
5 5 6
[1, 2, 3] [3, 1, 2]
[1, 2, 3] None
```

### `ex1_try_remove_while_looking.py`: Remove while looking

```
['bread', 'tea', 'jam', 'honey'] bread honey ['tea', 'jam']
['bread', 'tea', 'honey', 'milk'] True
[1, 2, 3] [3, 1, 2]
[1, 2, 3] None
```

### `ex1_try_index_out_of_range.py`: Index out of range (stops with an error on purpose)

```
Traceback (most recent call last):
  File "ex1_try_index_out_of_range.py", line 10, in <module>
    print(cart[10])
          ~~~~^^^^
IndexError: list index out of range
```
