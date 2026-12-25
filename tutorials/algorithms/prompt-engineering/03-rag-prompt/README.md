# Building a RAG prompt

Retrieves the matching handbook passage and builds a prompt that must answer only from it, cite it, or say "I don't know".

The Java and Python versions do the same thing and print the same output.

```bash
cd java
java RagPrompt.java
```

```bash
cd python
python example.py
```

What you should see (both):

```text
============================================================
Answer the question using ONLY the sources below. Cite them like [1].
If the sources do not contain the answer, reply exactly: I don't know.

Sources:
[1] Allergens: the pad thai contains peanuts; the falafel wrap contains sesame.

Question: Does the pad thai have peanuts?
Answer:
============================================================
Answer the question using ONLY the sources below. Cite them like [1].
If the sources do not contain the answer, reply exactly: I don't know.

Sources:
(no matching passages)

Question: What is the wifi password?
Answer:
```
