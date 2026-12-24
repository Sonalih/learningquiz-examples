"""Ep 3, the small RAG toolkit used by the scripts in this folder.

  chunk()   cut the policy book into cards
  embed()   turn text into a vector (a point on the "star map")
  search()  find the cards nearest to a question

Real systems use a neural embedding model and a vector database.
This one counts words instead, so it runs anywhere with no downloads,
but the steps are exactly the same.
"""
import math
import re
from collections import Counter
from pathlib import Path

STOP = set("a an the is are was of to in on and or for we our you your it its can do does be by at as if this that any not no with my me i how what when".split())


def chunk(path=Path(__file__).with_name("policies.txt")):
    cards = []
    for block in path.read_text(encoding="utf-8").split("# ")[1:]:
        title, _, body = block.partition("\n")
        cards.append({"title": title.strip(), "text": body.strip()})
    return cards


# A neural embedding model learns that "soggy", "crushed" and "damaged" mean
# similar things. This toy version writes a few of those links by hand, so you
# can see the effect: words with the same meaning land on the same star.
MEANING = {
    "damaged": ["soggy", "crushed", "broken", "spilled", "damaged", "cold"],
    "refund": ["refund", "money", "back", "compensation", "get"],
    "late": ["late", "delayed"],
    "cancel": ["cancel", "cancelled", "cancellation"],
    "deliver": ["deliver", "delivered", "delivery", "time", "today", "placed"],
    "nut": ["nut", "nuts", "peanut", "allergy", "allergie", "allergen"],
    "people": ["people", "team", "big", "large", "lot"],
}
TO_MEANING = {w: m for m, ws in MEANING.items() for w in ws}


def words(text, meaning=False):
    out = []
    for w in re.findall(r"[a-z0-9]+", text.lower()):
        if w in STOP or w.isdigit() or len(w) == 1:
            continue          # skip filler words, bare numbers and stray letters
        if w.endswith("s") and len(w) > 3:
            w = w[:-1]           # "refunds" -> "refund"
        if meaning:
            w = TO_MEANING.get(w, w)
        out.append(w)
    return out


def embed(text, meaning=False):
    return Counter(words(text, meaning))


def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a)
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0


def search(question, cards, k=2, meaning=True, title_weight=1):
    """title_weight > 1 counts each card's title words extra times."""
    q = embed(question, meaning)
    scored = [(cosine(q, embed((c["title"] + " ") * title_weight + c["text"], meaning)), c) for c in cards]
    return sorted(scored, key=lambda s: s[0], reverse=True)[:k]
