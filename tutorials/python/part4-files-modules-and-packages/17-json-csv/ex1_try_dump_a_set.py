# Python tutorial, lesson 17: Working with JSON and CSV
# Example 1, try this change: Dump a set.
# Learn it step by step on https://learningquiz.in

# expect-error: this version stops with an error on purpose, so you can see the message.

import csv
import io
import json

order = {"customer": "Ada", "items": [{"sku": "tea", "qty": 3}, {"sku": "jam", "qty": 1}], "paid": True, "note": {1, 2}}
text = json.dumps(order, indent=2)
print(text)
back = json.loads(text)
print(back == order, back["items"][0]["qty"] + 1)

raw = 'sku,qty,price\ntea,3,4.50\n"jam, strawberry",1,3.20\n'
total = 0
for row in csv.DictReader(io.StringIO(raw)):
    line = int(row["qty"]) * float(row["price"])
    total += line
    print(row["sku"], line)
print("total", round(total, 2))
