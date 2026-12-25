# Fitting a chat into a token budget

Keeps the system prompt and the newest messages that fit in 60 tokens; the oldest message is dropped.

The Java and Python versions do the same thing and print the same output.

```bash
cd java
java TokenBudget.java
```

```bash
cd python
python example.py
```

What you should see (both):

```text
system prompt: 15 tokens, budget 60
  drop  18 tokens  user      Hi! I ordered paneer tikka and dal makhani for my office team at noon.
  keep  12 tokens  assistant Thanks! Your order 4417 is confirmed for 12:00.
  keep   7 tokens  user      Can you add two more rotis?
  keep   9 tokens  assistant Done. Two rotis added to order 4417.
  keep   6 tokens  user      Where is my rider now?
sent: 49 tokens, 4 of 5 messages
The oldest message is dropped first. Real apps often replace it with a short summary instead.
```
