# Lesson 18: Modules, imports and the __main__ guard

From the **Python tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 0, Python for Data**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/python/part4-files-modules-and-packages/18-modules
python ex1.py
python ex1_try_import_a_missing_name.py
python ex1_try_use_a_missing_name.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
area: 12.57
[('to', 2), ('be', 2)]
2026-03-02
True
__name__ is __main__
```

### `ex1_try_import_a_missing_name.py`: Import a missing name (stops with an error on purpose)

```
Traceback (most recent call last):
  File "ex1_try_import_a_missing_name.py", line 8, in <module>
    from collections import Counters
ImportError: cannot import name 'Counters' from 'collections' (/lib/python3.12/collections/__init__.py). Did you mean: 'Counter'?
```

### `ex1_try_use_a_missing_name.py`: Use a missing name (stops with an error on purpose)

```
Traceback (most recent call last):
  File "ex1_try_use_a_missing_name.py", line 28, in <module>
    main()
  File "ex1_try_use_a_missing_name.py", line 18, in main
    print("area:", math.area(2))
                   ^^^^^^^^^
AttributeError: module 'math' has no attribute 'area'
```
