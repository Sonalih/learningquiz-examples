# Python tutorial, lesson 12: Special methods: __repr__, __eq__ and friends
# Example 1, original version.
# Learn it step by step on https://learningquiz.in

class Money:
    def __init__(self, amount, currency="EUR"):
        self.amount = amount
        self.currency = currency

    def __repr__(self):
        return f"Money({self.amount!r}, {self.currency!r})"

    def __eq__(self, other):
        return (self.amount, self.currency) == (other.amount, other.currency)

    def __lt__(self, other):
        return self.amount < other.amount

    def __hash__(self):
        return hash((self.amount, self.currency))


a, b, c = Money(5), Money(5), Money(3)
print(a, a == b, a is b)
print(sorted([a, c, Money(9)]))
print(len({a, b, c}))                 # a and b count once
