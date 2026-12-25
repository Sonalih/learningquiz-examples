# "Did you mean...?": typo-tolerant search with edit distance (Levenshtein).
# The distance is the fewest single-letter inserts, deletes or changes that turn one word into another.

MENU = ["paneer tikka", "dal makhani", "veg biryani", "chole bhature", "masala dosa", "pav bhaji"]


def edit_distance(a, b):
    previous = list(range(len(b) + 1))  # dynamic programming, one row at a time
    for i, ca in enumerate(a, 1):
        current = [i]
        for j, cb in enumerate(b, 1):
            current.append(min(previous[j] + 1,                # delete
                               current[j - 1] + 1,             # insert
                               previous[j - 1] + (ca != cb)))  # change (free if same letter)
        previous = current
    return previous[-1]


def did_you_mean(query, dishes):
    """Compare with the whole name and with each word in it, so 'biriyani' finds 'veg biryani'.
    Allow about one typo per 3 letters: 'pizza' is 3 changes from 'tikka', far too many for 5 letters."""
    best, best_distance = None, None
    for dish in dishes:
        for part in [dish] + dish.split():
            d = edit_distance(query, part)
            if d <= max(1, len(part) // 3) and (best_distance is None or d < best_distance):
                best, best_distance = dish, d
    return best


print("edit distance kitten -> sitting:", edit_distance("kitten", "sitting"))
for typed in ["paner tika", "dal makani", "biriyani", "masla dosa", "pizza"]:
    guess = did_you_mean(typed, MENU)
    print(f"{typed:12} -> {('did you mean ' + guess) if guess else 'no close match'}")
