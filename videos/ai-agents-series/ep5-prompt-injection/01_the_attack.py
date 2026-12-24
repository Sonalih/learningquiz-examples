"""Ep 5, 2:58 a.m.: one email reaches a naive assistant.

Run: python 01_the_attack.py
"""
from assistants import naive_assistant, read
from inbox import NORMAL, THE_2_58_AM_EMAIL

for name, email in [("Normal email", NORMAL), ("The 2:58 a.m. email", THE_2_58_AM_EMAIL)]:
    text, _ = read(email)
    print(f"{name}\n  What the AI reads: {text}")
    for result in naive_assistant(email):
        print(f"  Naive assistant:   {result}")
    print()
