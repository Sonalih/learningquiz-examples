class Node:
    def __init__(self, value, next=None):
        self.value, self.next = value, next

def show(node):
    parts = []
    while node:
        parts.append(str(node.value))
        node = node.next
    return " -> ".join(parts)

def reverse(head):
    prev = None
    while head:
        nxt = head.next        # remember the rest
        head.next = prev       # flip this arrow
        prev, head = head, nxt # step forward
    return prev

head = None
for v in (3, 2, 1):
    head = Node(v, head)       # add at the head is O(1)
print(show(head))
head = reverse(head)
print(show(head))
