# Vector search: cosine similarity

What a vector database does for RAG: the nearest dishes to a query vector by cosine similarity, keeping the top k with a heap.

The Java and Python versions do the same thing and print the same output.

```bash
cd java
java VectorSearch.java
```

```bash
cd python
python example.py
```

What you should see (both):

```text
cosine of same direction: 1.00 | nothing in common: 0.00
something spicy with paneer  -> paneer tikka (1.00), paneer paratha (0.57)
rice and lentils             -> khichdi (1.00), dal makhani (0.67)
a sweet                      -> gulab jamun (1.00)
```
