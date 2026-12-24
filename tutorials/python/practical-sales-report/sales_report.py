# Python tutorial, practical case: Sales CSV report
# The rescue from the video "Session 0, Python for Data": a sales file too big
# for a spreadsheet, summarised with plain Python (csv, collections, pathlib).
# Learn it step by step on https://learningquiz.in
#
#   python sales_report.py                    # makes a 200,000-row sample file
#   python sales_report.py --rows 2000000     # the 2-million-row file from the video

import argparse
import csv
import random
import time
from collections import Counter, defaultdict
from pathlib import Path

CITIES = ["Pune", "Mumbai", "Bengaluru", "Delhi", "Hyderabad", "Chennai"]
PRODUCTS = {"milk": 32.0, "bread": 45.0, "eggs": 84.0, "rice 5kg": 410.0, "mangoes 1kg": 180.0, "tea 250g": 140.0}


def make_sample(path, rows, seed=7):
    """Write a made-up orders file: order_id, city, product, qty, unit_price."""
    rnd = random.Random(seed)
    names = list(PRODUCTS)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["order_id", "city", "product", "qty", "unit_price"])
        for i in range(1, rows + 1):
            p = rnd.choice(names)
            qty = rnd.choice([1, 1, 1, 2, 2, 3])
            price = PRODUCTS[p] if rnd.random() > 0.001 else "oops"   # a few broken prices, like real files
            w.writerow([i, rnd.choice(CITIES), p, qty, price])


def summarise(path):
    revenue = defaultdict(float)
    orders = Counter()
    bad = 0
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                amount = int(row["qty"]) * float(row["unit_price"])
            except ValueError:
                bad += 1                       # skip broken rows, but count them
                continue
            revenue[row["city"]] += amount
            orders[row["city"]] += 1
    return revenue, orders, bad


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=int, default=200_000)
    args = parser.parse_args()

    path = Path(f"orders_{args.rows}.csv")
    if not path.exists():
        make_sample(path, args.rows)
    start = time.perf_counter()
    revenue, orders, bad = summarise(path)
    took = time.perf_counter() - start

    print(f"Read {sum(orders.values()) + bad:,} rows ({bad} broken rows skipped)\n")
    print(f"{'City':<10} {'Orders':>9} {'Revenue (Rs)':>15}")
    for city, total in sorted(revenue.items(), key=lambda kv: kv[1], reverse=True):
        print(f"{city:<10} {orders[city]:>9,} {total:>15,.0f}")
    print(f"{'Total':<10} {sum(orders.values()):>9,} {sum(revenue.values()):>15,.0f}")
    print(f"\nDone in {took:.1f} seconds. No spreadsheet was harmed.")


if __name__ == "__main__":
    main()
