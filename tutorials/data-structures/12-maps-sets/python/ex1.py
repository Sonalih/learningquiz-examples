from collections import Counter

text = "the cat and the dog and the bird"
counts = Counter(text.split())                   # a dict specialised for counting
print(dict(sorted(counts.items())))

recent = {"b": 2, "a": 1, "c": 3}                # dicts keep insertion order (Python 3.7+)
print(list(recent))

seen = set()
for w in text.split():
    if w in seen:
        print("duplicate:", w)
    seen.add(w)
print(sorted(seen))
