"""Ep 1, Nibbo's backpack: a context window holds only so much.

When the backpack is full, the oldest notes fall out and Nibbo forgets them.
A short running summary keeps the important facts.

Run: python 03_memory_backpack.py
"""

BACKPACK_WORDS = 20  # a tiny window so the effect is easy to see

conversation = [
    "Amara: Our biggest client is Old Street Bank.",
    "Leo: The office printer is broken again.",
    "Priya: A customer asked about gluten-free bread.",
    "Leo: Remember to order more lunch boxes.",
    "Amara: Lunch for the investor meeting is at 1 pm.",
]


def fill_backpack(notes, limit):
    kept, words = [], 0
    for note in reversed(notes):           # newest notes go in first
        n = len(note.split())
        if words + n > limit:
            break
        kept.insert(0, note)
        words += n
    return kept


def answer(backpack, question):
    text = " ".join(backpack)
    return "Old Street Bank" if "Old Street Bank" in text else "Sorry, I don't remember."


q = "Who is our biggest client?"
pack = fill_backpack(conversation, BACKPACK_WORDS)
print(f"Backpack holds {len(pack)} of {len(conversation)} notes:")
for note in pack:
    print("  -", note)
print("Q:", q)
print("Nibbo without a summary:", answer(pack, q))

summary = "Summary: biggest client is Old Street Bank."
pack = [summary] + fill_backpack(conversation, BACKPACK_WORDS - len(summary.split()))
print("\nWith a running summary at the top of the backpack:")
print("Nibbo:", answer(pack, q))
