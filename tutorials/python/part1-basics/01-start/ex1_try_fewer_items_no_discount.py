# Python tutorial, lesson 1: Running Python: indentation, comments and print
# Example 1, try this change: Fewer items, no discount.
# Learn it step by step on https://learningquiz.in

# greet a customer and print a total
name = "Ada"
price = 4.5
quantity = 2

print("Hello,", name)
if quantity >= 3:
    print("You get a discount")
    price = price * 0.9
print("Total:", price * quantity)
print("a", "b", "c", sep="-", end="!\n")
