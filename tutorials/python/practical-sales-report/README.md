# Practical case: Sales CSV report

From the **Python tutorial** on [learningquiz.in](https://learningquiz.in). This is the rescue at the end of the video **Session 0, Python for Data**: a sales file too big for a spreadsheet, summarised with plain Python (`csv`, `collections`, `pathlib`). No extra libraries needed.

## How to run

From the top folder of the repo:

```bash
cd tutorials/python/practical-sales-report
python sales_report.py                   # makes and reads a 200,000-row sample file
python sales_report.py --rows 2000000    # the 2-million-row file from the video
```

The first run writes a made-up `orders_<rows>.csv` next to the script (Git ignores it), then reads it.

## What you should see

With `--rows 2000000`:

```
Read 2,000,000 rows (1950 broken rows skipped)

City          Orders    Revenue (Rs)
Hyderabad    333,251      82,648,052
Pune         334,130      82,493,512
Delhi        332,329      82,381,925
Bengaluru    332,731      82,369,308
Mumbai       333,388      82,368,077
Chennai      332,221      82,156,422
Total      1,998,050     494,417,296

Done in 2.9 seconds. No spreadsheet was harmed.
```

The seconds depend on your computer. The numbers are the same everywhere, because the sample data uses a fixed random seed.
