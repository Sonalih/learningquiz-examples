# Validating model output and retrying

Extracts the JSON from a model reply, checks the fields, and retries with the error. A stand-in model is used, so no API key is needed.

The Java and Python versions do the same thing and print the same output.

```bash
cd java
java ValidateAndRetry.java
```

```bash
cd python
python example.py
```

What you should see (both):

```text
attempt 1 reply: Sure! Here is the order: {"item": "pad thai", "quantity": "two"}
  rejected: quantity must be a whole number from 1 to 20
attempt 2 reply: Sorry about that. {"item": "pad thai", "quantity": 2, "notes": "no peanuts"}
valid order: item=pad thai, quantity=2, notes=no peanuts
```
