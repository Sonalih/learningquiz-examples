# Lesson 5: File formats and storage: CSV, JSON, Parquet, lake and warehouse

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 1, Data Engineering**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part1-data-engineering/05-formats
python ex1.py
python ex1_try_ask_for_the_next_day.py
python ex1_try_partition_by_action.py
python ex2.py
python ex2_try_keep_the_zip_code_as_text.py
python ex2_try_flatten_nested_json.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
['2025-01-15', '2025-01-16']
(2, 2)
  user_id          event_time
0      u1 2025-01-15 09:00:00
1      u2 2025-01-15 09:05:00
145 characters as CSV
233 characters as JSON Lines
{'event_time': dtype('<M8[ns]'), 'user_id': dtype('O'), 'action': dtype('O'), 'dt': dtype('O')}
```

### `ex1_try_ask_for_the_next_day.py`: Ask for the next day

```
['2025-01-15', '2025-01-16']
(1, 2)
  user_id          event_time
2      u1 2025-01-16 10:00:00
145 characters as CSV
233 characters as JSON Lines
{'event_time': dtype('<M8[ns]'), 'user_id': dtype('O'), 'action': dtype('O'), 'dt': dtype('O')}
```

### `ex1_try_partition_by_action.py`: Partition by action

```
['buy', 'view']
(1, 2)
  user_id          event_time
1      u2 2025-01-15 09:05:00
126 characters as CSV
214 characters as JSON Lines
{'event_time': dtype('<M8[ns]'), 'user_id': dtype('O'), 'action': dtype('O'), 'dt': dtype('O')}
```

### `ex2.py`: Original

```
[2134, 10001, 94105]
['fragile, handle with care', 'gift', 'say "hi" twice']
146.75
```

### `ex2_try_keep_the_zip_code_as_text.py`: Keep the zip code as text

```
['02134', '10001', '94105']
['fragile, handle with care', 'gift', 'say "hi" twice']
146.75
```

### `ex2_try_flatten_nested_json.py`: Flatten nested JSON

```
['id', 'tags', 'user.name', 'user.city']
['Pune', 'Leeds']
[['new', 'mobile'], []]
```
