# Text search: naive vs KMP

Finds a pattern in 1,000 characters of text. KMP's prefix table lets it skip re-reading text it already matched: 1,800 comparisons instead of 9,055.

The Java and Python versions do the same thing and print the same output.

```bash
cd java
java KmpSearch.java
```

```bash
cd python
python example.py
```

What you should see (both):

```text
prefix table of aaaaaaaaab -> 0 1 2 3 4 5 6 7 8 0
naive: 20 matches, 9055 character comparisons
KMP:   20 matches, 1800 character comparisons
same matches: true | first three at 40 90 140
```
