# Python tutorial, lesson 11: Classes, objects and self
# Example 1, try this change: Forget self.
# Learn it step by step on https://learningquiz.in

# expect-error: this version stops with an error on purpose, so you can see the message.

class Product:
    currency = "EUR"                      # shared by every Product

    def __init__(self, name, price, stock=0):
        self.name = name                  # belongs to this object
        self.price = price
        self.stock = stock

    def sell(qty):
        if qty > self.stock:
            return False
        self.stock -= qty
        return True

    def label(self):
        return f"{self.name}: {self.price:.2f} {self.currency} ({self.stock} left)"


tea = Product("Tea", 3.5, 10)
jam = Product("Jam", 4.0)
print(tea.label())
print(tea.sell(4), tea.label())
print(jam.sell(1), jam.label())
Product.currency = "USD"
print(tea.label())
