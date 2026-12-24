# Lesson 17: Working with JSON and CSV

From the **Python tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 0, Python for Data**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/python/part4-files-modules-and-packages/17-json-csv
python ex1.py
python ex1_try_dump_a_set.py
python ex1_try_forget_to_convert.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
{
  "customer": "Ada",
  "items": [
    {
      "sku": "tea",
      "qty": 3
    },
    {
      "sku": "jam",
      "qty": 1
    }
  ],
  "paid": true,
  "note": null
}
True 4
tea 13.5
jam, strawberry 3.2
total 16.7
```

### `ex1_try_dump_a_set.py`: Dump a set (stops with an error on purpose)

```
Traceback (most recent call last):
  File "ex1_try_dump_a_set.py", line 12, in <module>
    text = json.dumps(order, indent=2)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/lib/python3.12/json/__init__.py", line 238, in dumps
    **kw).encode(obj)
          ^^^^^^^^^^^
  File "/lib/python3.12/json/encoder.py", line 202, in encode
    chunks = list(chunks)
             ^^^^^^^^^^^^
  File "/lib/python3.12/json/encoder.py", line 432, in _iterencode
    yield from _iterencode_dict(o, _current_indent_level)
  File "/lib/python3.12/json/encoder.py", line 406, in _iterencode_dict
    yield from chunks
  File "/lib/python3.12/json/encoder.py", line 439, in _iterencode
    o = _default(o)
        ^^^^^^^^^^^
  File "/lib/python3.12/json/encoder.py", line 180, in default
    raise TypeError(f'Object of type {o.__class__.__name__} '
TypeError: Object of type set is not JSON serializable
```

### `ex1_try_forget_to_convert.py`: Forget to convert (stops with an error on purpose)

```
{
  "customer": "Ada",
  "items": [
    {
      "sku": "tea",
      "qty": 3
    },
    {
      "sku": "jam",
      "qty": 1
    }
  ],
  "paid": true,
  "note": null
}
True 4
Traceback (most recent call last):
  File "ex1_try_forget_to_convert.py", line 20, in <module>
    line = row["qty"] * row["price"]
           ~~~~~~~~~~~^~~~~~~~~~~~~~
TypeError: can't multiply sequence by non-int of type 'str'
```
