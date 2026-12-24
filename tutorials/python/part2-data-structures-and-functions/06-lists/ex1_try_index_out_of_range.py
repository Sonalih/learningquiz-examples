# Python tutorial, lesson 6: Lists: ordered, changeable and shared
# Example 1, try this change: Index out of range.
# Learn it step by step on https://learningquiz.in

# expect-error: this version stops with an error on purpose, so you can see the message.

cart = ["tea", "jam"]
cart.append("honey")
cart.insert(0, "bread")
print(cart[10])

alias = cart
alias.append("milk")
copy = cart.copy()
copy.append("eggs")
print(len(cart), len(alias), len(copy))

nums = [3, 1, 2]
print(sorted(nums), nums)
result = nums.sort()
print(nums, result)
