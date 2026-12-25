# Linear and binary search

Looks for prices in 20,000 sorted prices, counting the steps: up to 20,000 for linear search, at most 15 for binary search. Also finds the first price at or above a budget (lower bound).

The Java and Python versions do the same thing and print the same output.

```bash
cd java
java LinearAndBinarySearch.java
```

```bash
cd python
python example.py
```

What you should see (both):

```text
find      5: linear -> index      0 in      1 steps | binary -> index      0 in 14 steps
find  50000: linear -> index   9999 in  10000 steps | binary -> index   9999 in  1 steps
find 100000: linear -> index  19999 in  20000 steps | binary -> index  19999 in 15 steps
find      7: linear -> index     -1 in  20000 steps | binary -> index     -1 in 14 steps
first price >= 333: 335 at index 66
binary search needs sorted data; log2(20000) is about 14.3, so at most 15 steps
```
