from collections import deque

class Node:
    def __init__(self, key, left=None, right=None):
        self.key, self.left, self.right = key, left, right

def inorder(n):
    return inorder(n.left) + [n.key] + inorder(n.right) if n else []      # left, node, right

def preorder(n):
    return [n.key] + preorder(n.left) + preorder(n.right) if n else []    # node, left, right

def postorder(n):
    return postorder(n.left) + postorder(n.right) + [n.key] if n else []  # left, right, node

def level_order(root):
    out, queue = [], deque([root])
    while queue:
        n = queue.popleft()
        out.append(n.key)
        queue.extend(c for c in (n.left, n.right) if c)
    return out

tree = Node(4, Node(2, Node(1), Node(3)), Node(6, Node(5), Node(7)))
print("in-order:   ", inorder(tree))
print("pre-order:  ", preorder(tree))
print("post-order: ", postorder(tree))
print("level-order:", level_order(tree))
