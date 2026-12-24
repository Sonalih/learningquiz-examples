"""Ep 3, the library: cut the policy into cards, then find the nearest cards.

First by matching exact words, then by meaning (like a real embedding model).

Run: python 02_cards_and_stars.py
"""
from rag import chunk, search

cards = chunk()
print(f"The policy book became {len(cards)} cards:")
for c in cards:
    print(f"  [{c['title']}] {len(c['text'].split())} words")

question = "My salad arrived soggy. What do I get?"
print(f"\nQuestion: {question}")
for label, meaning in (("Matching exact words", False), ("Matching meaning", True)):
    print(f"  {label}:")
    for score, card in search(question, cards, k=3, meaning=meaning):
        print(f"    {score:.2f}  {card['title']}")
