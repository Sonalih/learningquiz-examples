# Lesson 12: Special methods: __repr__, __eq__ and friends

From the **Python tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 0, Python for Data**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/python/part3-objects-and-errors/12-special
python ex1.py
python ex1_try_remove_hash.py
python ex1_try_remove_eq.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
Money(5, 'EUR') True False
[Money(3, 'EUR'), Money(5, 'EUR'), Money(9, 'EUR')]
2
```

### `ex1_try_remove_hash.py`: Remove __hash__ (stops with an error on purpose)

```
Money(5, 'EUR') True False
[Money(3, 'EUR'), Money(5, 'EUR'), Money(9, 'EUR')]
Traceback (most recent call last):
  File "ex1_try_remove_hash.py", line 26, in <module>
    print(len({a, b, c}))                 # a and b count once
              ^^^^^^^^^
TypeError: unhashable type: 'Money'
```

### `ex1_try_remove_eq.py`: Remove __eq__

```
Money(5, 'EUR') False False
[Money(3, 'EUR'), Money(5, 'EUR'), Money(9, 'EUR')]
3
```
