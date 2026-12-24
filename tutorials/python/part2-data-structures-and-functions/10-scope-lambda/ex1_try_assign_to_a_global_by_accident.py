# Python tutorial, lesson 10: Scope, closures and lambda
# Example 1, try this change: Assign to a global by accident.
# Learn it step by step on https://learningquiz.in

# expect-error: this version stops with an error on purpose, so you can see the message.

rate = 0.2                          # global

def price_with_tax(price):
    rate = rate + 0.1
    return price * (1 + rate)
print(price_with_tax(100))

def make_adder(n):
    def add(x):
        return x + n                # remembers n: a closure
    return add
add5 = make_adder(5)
print(add5(10), make_adder(1)(10))

def make_counter():
    count = 0
    def step():
        nonlocal count
        count += 1
        return count
    return step
c = make_counter()
print(c(), c(), c())

people = [("Ada", 36), ("Bo", 29), ("Cy", 41)]
print(sorted(people, key=lambda p: p[1]))
