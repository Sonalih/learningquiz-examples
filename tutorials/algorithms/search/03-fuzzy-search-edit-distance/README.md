# Fuzzy search: edit distance

"Did you mean...?" for typed dish names, with Levenshtein edit distance (dynamic programming), matched against whole names and single words, allowing about one typo per 3 letters.

The Java and Python versions do the same thing and print the same output.

```bash
cd java
java FuzzySearch.java
```

```bash
cd python
python example.py
```

What you should see (both):

```text
edit distance kitten -> sitting: 3
paner tika   -> did you mean paneer tikka
dal makani   -> did you mean dal makhani
biriyani     -> did you mean veg biryani
masla dosa   -> did you mean masala dosa
pizza        -> no close match
```
