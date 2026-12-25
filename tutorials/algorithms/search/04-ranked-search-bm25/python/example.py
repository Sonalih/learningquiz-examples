# Ranked text search, the way search engines start: an inverted index and BM25 scoring.
# BM25 rewards words that are rare across all documents and frequent in this one,
# and stops a long document from winning just by being long.
import math
import re

DOCS = {
    "faq-refunds": "Refunds for late orders. An order that is late by more than 45 minutes gets a full refund.",
    "faq-allergens": "Allergens: the pad thai contains peanuts. The falafel wrap contains sesame.",
    "faq-delivery": "Delivery hours are 11:30 to 14:30. Late orders are rare; riders track every order.",
    "faq-veg": "Vegetarian dishes: falafel wrap, jacket potato and dal. All vegetarian dishes are marked.",
}
K1, B = 1.5, 0.75


def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())


index, lengths = {}, {}  # inverted index: word -> {doc: how many times}
for doc_id, text in DOCS.items():
    tokens = words(text)
    lengths[doc_id] = len(tokens)
    for w in tokens:
        index.setdefault(w, {}).setdefault(doc_id, 0)
        index[w][doc_id] += 1
average = sum(lengths.values()) / len(lengths)


def bm25(query):
    scores = {}
    for w in words(query):
        postings = index.get(w, {})
        if not postings:
            continue
        idf = math.log(1 + (len(DOCS) - len(postings) + 0.5) / (len(postings) + 0.5))
        for doc_id, tf in postings.items():
            norm = tf * (K1 + 1) / (tf + K1 * (1 - B + B * lengths[doc_id] / average))
            scores[doc_id] = scores.get(doc_id, 0.0) + idf * norm
    return sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))


print("index entry for late:", ", ".join(f"{d}={n}" for d, n in index["late"].items()))
for query in ["late order refund", "does the pad thai have peanuts", "vegetarian", "wifi password"]:
    hits = bm25(query)
    shown = ", ".join(f"{d} ({s:.2f})" for d, s in hits[:2]) or "no results"
    print(f"{query:32} -> {shown}")
