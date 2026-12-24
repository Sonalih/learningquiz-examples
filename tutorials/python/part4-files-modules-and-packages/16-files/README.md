# Lesson 16: Reading and writing files with with and pathlib

From the **Python tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 0, Python for Data**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/python/part4-files-modules-and-packages/16-files
python ex1.py
python ex1_try_overwrite_instead_of_append.py
python ex1_try_read_a_missing_file.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
1 tea
2 jam
3 honey
True .txt notes 3
data/2026/report.csv
```

### `ex1_try_overwrite_instead_of_append.py`: Overwrite instead of append

```
1 honey
True .txt notes 1
data/2026/report.csv
```

### `ex1_try_read_a_missing_file.py`: Read a missing file (stops with an error on purpose)

```
Traceback (most recent call last):
  File "ex1_try_read_a_missing_file.py", line 16, in <module>
    with open("missing.txt", encoding="utf-8") as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'missing.txt'
```
