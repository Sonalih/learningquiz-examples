# Lesson 2: Databases and SQL from Python with SQLAlchemy

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 1, Data Engineering**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part1-data-engineering/02-sqlalchemy
python ex1.py
python ex1_try_lower_the_threshold.py
python ex1_try_forget_to_commit.py
python ex2.py
python ex2_try_add_the_same_email_twice.py
python ex2_try_delete_the_user.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
  customer  total
0     Asha   40.0
```

### `ex1_try_lower_the_threshold.py`: Lower the threshold

```
  customer  total
0     Asha   40.0
1      Ben   12.5
```

### `ex1_try_forget_to_commit.py`: Forget to commit

```
Empty DataFrame
Columns: [customer, total]
Index: []
```

### `ex2.py`: Original

```
1 Charlie charlie@example.com
charlie.new@example.com
```

### `ex2_try_add_the_same_email_twice.py`: Add the same email twice (stops with an error on purpose)

```
sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) UNIQUE constraint failed: users.email
```

### `ex2_try_delete_the_user.py`: Delete the user

```
0
```
