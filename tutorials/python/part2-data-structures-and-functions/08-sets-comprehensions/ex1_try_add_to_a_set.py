# Python tutorial, lesson 8: Sets and comprehensions
# Example 1, try this change: Add to a set.
# Learn it step by step on https://learningquiz.in

tags = ["python", "web", "python", "data", "web", "python"]
unique = set(tags)
print(sorted(unique), len(unique))

a = {"ann", "bob", "cy"}
b = {"bob", "cy", "di"}
print(sorted(a | b), sorted(a & b), sorted(a - b))

nums = range(1, 11)
squares = [n * n for n in nums if n % 2 == 0]
lengths = {word: len(word) for word in ["tea", "coffee"]}
print(squares, lengths)
unique.add('python')
unique.add('ai')
print(sorted(unique))
