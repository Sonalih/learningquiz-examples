# Python tutorial, lesson 13: Inheritance, super() and duck typing
# Example 1, try this change: Call a missing method.
# Learn it step by step on https://learningquiz.in

# expect-error: this version stops with an error on purpose, so you can see the message.

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def describe(self):
        return f"{self.name} costs {self.price:.2f}"


class Book(Product):
    def __init__(self, name, price, author):
        super().__init__(name, price)     # reuse the parent's setup
        self.author = author

    def describe(self):                   # override
        return super().describe() + f", by {self.author}"


class Gift:                               # not a Product, but has describe()
    def describe(self):
        return "A surprise"

items_extra = [object()]
items_extra[0].describe()


items = [Product("Tea", 3.5), Book("Moonlight", 9.99, "Ada Rowe"), Gift()]
for item in items:
    print(item.describe())
print(isinstance(items[1], Product), isinstance(items[2], Product))
print([cls.__name__ for cls in Book.__mro__])
