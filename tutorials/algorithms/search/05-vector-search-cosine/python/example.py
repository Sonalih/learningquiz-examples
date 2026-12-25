# Vector search: turn texts into vectors, then find the nearest ones by cosine similarity.
# This is what a vector database does for RAG. Real systems use an embedding model;
# here each vector simply counts a few food words, so you can see every number.
import heapq
import math

FEATURES = ["spicy", "sweet", "rice", "bread", "paneer", "lentil"]
DISHES = {
    "paneer tikka": [3, 0, 0, 0, 3, 0],
    "dal makhani": [1, 0, 0, 0, 0, 3],
    "veg biryani": [2, 0, 3, 0, 0, 0],
    "gulab jamun": [0, 3, 0, 0, 0, 0],
    "paneer paratha": [1, 0, 0, 3, 2, 0],
    "khichdi": [0, 0, 2, 0, 0, 2],
}


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))


def nearest(query, k=2):
    # heapq.nlargest keeps only the best k while scanning, instead of sorting everything
    best = heapq.nlargest(k, ((cosine(query, v), name) for name, v in DISHES.items()))
    return [(score, name) for score, name in best if score > 0]  # 0 means nothing in common


print(f"cosine of same direction: {cosine([1, 2], [2, 4]):.2f} | nothing in common: {cosine([1, 0], [0, 1]):.2f}")
for label, query in [("something spicy with paneer", [2, 0, 0, 0, 2, 0]),
                     ("rice and lentils", [0, 0, 1, 0, 0, 1]),
                     ("a sweet", [0, 1, 0, 0, 0, 0])]:
    top = ", ".join(f"{name} ({score:.2f})" for score, name in nearest(query))
    print(f"{label:28} -> {top}")
