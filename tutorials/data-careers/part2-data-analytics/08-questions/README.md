# Lesson 8: From business question to metric: KPIs, grain and definitions

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 2, Data Analytics**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part2-data-analytics/08-questions
python ex1.py
python ex1_try_plot_conversion_by_channel.py
python ex1_try_add_a_social_channel.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
         sessions  orders  conversion_rate
channel                                   
ads             3       1         0.333333
email           2       1         0.500000
organic         1       0         0.000000
```

### `ex1_try_plot_conversion_by_channel.py`: Plot conversion by channel

```
         sessions  orders  conversion_rate
channel                                   
ads             3       1         0.333333
email           2       1         0.500000
organic         1       0         0.000000
```

### `ex1_try_add_a_social_channel.py`: Add a social channel

```
         sessions  orders  conversion_rate
channel                                   
ads             3       1         0.333333
email           2       1         0.500000
organic         1       0         0.000000
social          2       2         1.000000
```
