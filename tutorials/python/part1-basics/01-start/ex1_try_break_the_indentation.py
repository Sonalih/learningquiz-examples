# Python tutorial, lesson 1: Running Python: indentation, comments and print
# Example 1, try this change: Break the indentation.
# Learn it step by step on https://learningquiz.in

# expect-error: this version stops with an error on purpose, so you can see the message.

# greet a customer and print a total
name = "Ada"
price = 4.5
quantity = 3

print("Hello,", name)
if quantity >= 3:
    print("You get a discount")
   price = price * 0.9
print("Total:", price * quantity)
print("a", "b", "c", sep="-", end="!\n")
