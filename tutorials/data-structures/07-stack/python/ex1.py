def balanced(text):
    stack = []
    pairs = {")": "(", "]": "[", "}": "{"}
    for c in text:
        if c in "([{":
            stack.append(c)                    # remember every opener
        elif c in pairs:
            if not stack or stack.pop() != pairs[c]:
                return False                   # closer with no opener, or the wrong one
    return not stack                           # nothing left open

for s in ("({[]})", "(]", "((", "a[b]{c}"):
    print(s, "->", balanced(s))
