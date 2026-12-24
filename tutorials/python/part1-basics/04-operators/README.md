# Lesson 4: Operators, truthiness and the == versus is trap

From the **Python tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 0, Python for Data**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/python/part1-basics/04-operators
python ex1.py
python ex1_try_mutate_through_the_second_name.py
python ex1_try_a_real_name.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
0 is falsy
1 is truthy
'' is falsy
'tea' is truthy
[] is falsy
[0] is truthy
None is falsy
True False True
True 3 1 1024
hello guest
True True
```

### `ex1_try_mutate_through_the_second_name.py`: Mutate through the second name

```
0 is falsy
1 is truthy
'' is falsy
'tea' is truthy
[] is falsy
[0] is truthy
None is falsy
[1, 2, 3] [1, 2] [1, 2, 3]
True 3 1 1024
hello guest
True True
```

### `ex1_try_a_real_name.py`: A real name

```
0 is falsy
1 is truthy
'' is falsy
'tea' is truthy
[] is falsy
[0] is truthy
None is falsy
True False True
True 3 1 1024
hello Ada
True True
```
