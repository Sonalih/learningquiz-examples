"""Ep 3, the exam: does the library find the right card for real questions?

An eval is a list of questions with the answer we expect.
We score each search method, so changes are measured, not guessed.

Run: python 04_eval.py
"""
from rag import chunk, search

EXAM = [
    ("My lunch came late, can I get money back?", "Refunds"),
    ("My salad arrived soggy. What do I get?", "Refunds"),
    ("The box was crushed when it arrived", "Refunds"),
    ("What time do you deliver to my office?", "Delivery times"),
    ("Can I order at 11 for today?", "Delivery times"),
    ("Is anything totally free of nuts?", "Allergies"),
    ("I want to cancel today's order", "Cancellations"),
    ("Does the vegan box have honey in it?", "Vegan meals"),
    ("We need lunch for 30 people next week", "Large orders"),
]

cards = chunk()
METHODS = [
    ("Exact words", False, 1),
    ("Meaning", True, 1),
    ("Meaning + titles x2", True, 2),   # card titles count twice
]
for label, meaning, tw in METHODS:
    right = 0
    fails = []
    for q, expected in EXAM:
        top = search(q, cards, k=1, meaning=meaning, title_weight=tw)[0][1]["title"]
        if top == expected:
            right += 1
        else:
            fails.append(f"{q} -> {top}")
    print(f"{label:<20} {right}/{len(EXAM)} correct")
    for f in fails:
        print(f"    FAIL  {f}")
