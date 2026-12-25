from collections import Counter

names = ["ann", "bob", "ann", "cy"]
unique = list(dict.fromkeys(names))        # a set that keeps first-seen order
visits = Counter(names)
print("list:", names, "size", len(names))
print("set: ", unique, "size", len(unique))
print("map: ", dict(sorted(visits.items())))
print("is cy known?", "cy" in set(names))
