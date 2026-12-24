"""Ep 3, the fix: answer only from the fetched cards, and say where it came from.

Run: python 03_answer_with_source.py
"""
from rag import chunk, search

MIN_SCORE = 0.10   # below this, the library has nothing useful


def answer(question, cards):
    hits = search(question, cards, k=1, title_weight=2)
    score, card = hits[0]
    if score < MIN_SCORE:
        return "I don't know that one. I'll ask Priya.", None
    return card["text"], card["title"]


cards = chunk()
for q in ["My salad arrived soggy. What do I get?",
          "Can I cancel my order at 10:30?",
          "Do you sell birthday cakes?"]:
    text, source = answer(q, cards)
    print(f"Customer: {q}")
    print(f"Nibbo:    {text}")
    print(f"Source:   {source or 'none, so Nibbo asks a human'}\n")
