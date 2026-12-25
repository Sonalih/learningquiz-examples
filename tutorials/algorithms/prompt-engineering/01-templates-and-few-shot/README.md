# Prompt templates and few-shot examples

Builds a classification prompt from a template, with 0 and with 3 examples.

The Java and Python versions do the same thing and print the same output.

```bash
cd java
java FewShotPrompt.java
```

```bash
cd python
python example.py
```

What you should see (both):

```text
----- 0-shot prompt (157 characters) -----
Sort the customer message into one label: REFUND, ALLERGEN, DELIVERY or OTHER.
Answer with the label only.

Message: is there peanut in the pad thai??
Label:
----- 3-shot prompt (335 characters) -----
Sort the customer message into one label: REFUND, ALLERGEN, DELIVERY or OTHER.
Answer with the label only.

Message: My order came 1 hour late, I want my money back
Label: REFUND

Message: Does the falafel wrap have sesame?
Label: ALLERGEN

Message: Where is my rider?
Label: DELIVERY

Message: is there peanut in the pad thai??
Label:
-----
Few-shot costs more characters, but the model copies the format: one word, from our list.
```
