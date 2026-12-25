# Ranked search: inverted index and BM25

How search engines rank results: an inverted index of the words in 4 help pages, scored with BM25.

The Java and Python versions do the same thing and print the same output.

```bash
cd java
java Bm25Search.java
```

```bash
cd python
python example.py
```

What you should see (both):

```text
index entry for late: faq-refunds=2, faq-delivery=1
late order refund                -> faq-refunds (2.63), faq-delivery (1.32)
does the pad thai have peanuts   -> faq-allergens (5.92)
vegetarian                       -> faq-veg (1.78)
wifi password                    -> no results
```
