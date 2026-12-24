# Lesson 7: Tuples and dictionaries

From the **Python tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 0, Python for Data**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/python/part2-data-structures-and-functions/07-tuples-dicts
python ex1.py
python ex1_try_a_missing_key.py
python ex1_try_a_list_as_a_key.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
3 4 3
36 unknown True
Ada is 36
Bo is 29
Cy is 41
treasure
2 9
```

### `ex1_try_a_missing_key.py`: A missing key (stops with an error on purpose)

```
3 4 3
Traceback (most recent call last):
  File "ex1_try_a_missing_key.py", line 13, in <module>
    print(ages["Zed"])
          ~~~~^^^^^^^
KeyError: 'Zed'
```

### `ex1_try_a_list_as_a_key.py`: A list as a key (stops with an error on purpose)

```
3 4 3
36 unknown True
Ada is 36
Bo is 29
Cy is 41
Traceback (most recent call last):
  File "ex1_try_a_list_as_a_key.py", line 17, in <module>
    grid = {[0, 0]: "start"}
           ^^^^^^^^^^^^^^^^^
TypeError: unhashable type: 'list'
```
