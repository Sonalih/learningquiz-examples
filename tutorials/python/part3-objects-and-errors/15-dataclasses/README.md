# Lesson 15: Dataclasses: classes without the boilerplate

From the **Python tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 0, Python for Data**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/python/part3-objects-and-errors/15-dataclasses
python ex1.py
python ex1_try_mutable_default.py
python ex1_try_do_not_freeze.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original (stops with an error on purpose)

```
Product(price=3.5, name='Tea', tags=['hot'])
True Tea
Point(x=1, y=2) start
Product(price='cheap', name=2, tags=[])
Traceback (most recent call last):
  File "ex1.py", line 30, in <module>
    p.x = 10
    ^^^
  File "<string>", line 4, in __setattr__
dataclasses.FrozenInstanceError: cannot assign to field 'x'
```

### `ex1_try_mutable_default.py`: Mutable default (stops with an error on purpose)

```
Traceback (most recent call last):
  File "ex1_try_mutable_default.py", line 10, in <module>
    @dataclass(order=True)
     ^^^^^^^^^^^^^^^^^^^^^
  File "/lib/python3.12/dataclasses.py", line 1265, in wrap
    return _process_class(cls, init, repr, eq, order, unsafe_hash,
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/lib/python3.12/dataclasses.py", line 994, in _process_class
    cls_fields.append(_get_field(cls, name, type, kw_only))
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/lib/python3.12/dataclasses.py", line 852, in _get_field
    raise ValueError(f'mutable default {type(f.default)} for field '
ValueError: mutable default <class 'list'> for field tags is not allowed: use default_factory
```

### `ex1_try_do_not_freeze.py`: Do not freeze (stops with an error on purpose)

```
Product(price=3.5, name='Tea', tags=['hot'])
True Tea
Traceback (most recent call last):
  File "ex1_try_do_not_freeze.py", line 28, in <module>
    print(p, {p: "start"}[Point(1, 2)])
             ^^^^^^^^^^^^
TypeError: unhashable type: 'Point'
```
