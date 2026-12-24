# Lesson 3: Strings: f-strings, slicing and methods

From the **Python tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 0, Python for Data**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/python/part1-basics/03-strings
python ex1.py
python ex1_try_try_to_change_a_character.py
python ex1_try_pad_and_align.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
Ada bought 3 x 4.50 = 13.50
yth Py hon nohtyP
PYTHON Jython Python
['ada', 'grace', 'linus'] ada|grace|linus
10 NAÏVE CAFÉ
```

### `ex1_try_try_to_change_a_character.py`: Try to change a character (stops with an error on purpose)

```
Ada bought 3 x 4.50 = 13.50
yth Py hon nohtyP
Traceback (most recent call last):
  File "ex1_try_try_to_change_a_character.py", line 12, in <module>
    s[0] = "J"
    ~^^^
TypeError: 'str' object does not support item assignment
```

### `ex1_try_pad_and_align.py`: Pad and align

```
[     Ada] [003] [   4.500]
yth Py hon nohtyP
PYTHON Jython Python
['ada', 'grace', 'linus'] ada|grace|linus
10 NAÏVE CAFÉ
```
