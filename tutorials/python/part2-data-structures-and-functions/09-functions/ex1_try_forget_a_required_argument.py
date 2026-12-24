# Python tutorial, lesson 9: Functions: arguments, defaults and the mutable default trap
# Example 1, try this change: Forget a required argument.
# Learn it step by step on https://learningquiz.in

# expect-error: this version stops with an error on purpose, so you can see the message.

def total(price, quantity=1, *, tax=0.0):
    """Price times quantity, plus tax."""
    return round(price * quantity * (1 + tax), 2)

print(total())

def add_bad(x, items=[]):
    items.append(x)
    return items

def add_good(x, items=None):
    if items is None:
        items = []
    items.append(x)
    return items

print(add_bad(1), add_bad(2))
print(add_good(1), add_good(2))

def show(*args, **kwargs):
    print(args, kwargs)
show(1, 2, color="red")

words = ["pear", "fig", "banana"]
print(sorted(words, key=len))
