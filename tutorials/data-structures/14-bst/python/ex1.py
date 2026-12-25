class Node:
    def __init__(self, key):
        self.key, self.left, self.right = key, None, None

def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)         # smaller keys go left
    elif key > root.key:
        root.right = insert(root.right, key)       # larger keys go right
    return root

def height(n):
    return 0 if n is None else 1 + max(height(n.left), height(n.right))

def contains(n, key):
    while n and n.key != key:
        n = n.left if key < n.key else n.right
    return n is not None

chain = balanced = None
for k in range(1, 8):
    chain = insert(chain, k)                        # sorted input
for k in (4, 2, 6, 1, 3, 5, 7):
    balanced = insert(balanced, k)                  # same keys, better order
print(f"height sorted order: {height(chain)}, mixed order: {height(balanced)}")
print(f"contains 5: {contains(balanced, 5)}, contains 9: {contains(balanced, 9)}")
