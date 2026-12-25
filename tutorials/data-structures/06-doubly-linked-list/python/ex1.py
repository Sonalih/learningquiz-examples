class Node:
    def __init__(self, val):
        self.val, self.prev, self.next = val, None, None


class DList:
    def __init__(self):
        self.head, self.tail = Node("<head>"), Node("<tail>")      # sentinels: no None checks at the ends
        self.head.next, self.tail.prev = self.tail, self.head
        self.size = 0

    def insert_before(self, at, val):                             # four pointer changes, whatever the list length
        n = Node(val)
        n.prev, n.next = at.prev, at
        at.prev.next = n
        at.prev = n
        self.size += 1
        return n

    def add_first(self, val):
        return self.insert_before(self.head.next, val)

    def add_last(self, val):
        return self.insert_before(self.tail, val)

    def remove(self, n):                                          # O(1) when you already hold the node
        n.prev.next, n.next.prev = n.next, n.prev
        self.size -= 1

    def forward(self):
        out, n = [], self.head.next
        while n is not self.tail:
            out.append(n.val)
            n = n.next
        return " ".join(out)

    def backward(self):
        out, n = [], self.tail.prev
        while n is not self.head:
            out.append(n.val)
            n = n.prev
        return " ".join(out)


lst = DList()
lst.add_last("A"); b = lst.add_last("B"); c = lst.add_last("C")
lst.add_first("Z")
print("forward: ", lst.forward(), f"  (size {lst.size})")
print("backward:", lst.backward())
lst.remove(b)                                                     # no search needed: b knows its neighbours
print("after removing B:", lst.forward())
lst.remove(c); lst.add_first("C")                                 # "move to front", the heart of an LRU cache
print("C moved to front: ", lst.forward())
