# Python tutorial, lesson 6: Lists: ordered, changeable and shared
# Example 1, try this change: Remove while looking.
# Learn it step by step on https://learningquiz.in

cart = ["tea", "jam"]
cart.append("honey")
cart.insert(0, "bread")
print(cart, cart[0], cart[-1], cart[1:3])

alias = cart
alias.append("milk")
copy = cart.copy()
copy.append("eggs")
cart.remove("jam")
print(cart, alias is cart)

nums = [3, 1, 2]
print(sorted(nums), nums)
result = nums.sort()
print(nums, result)
