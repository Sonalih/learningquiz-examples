from collections import deque

tickets = deque()
tickets.append("ticket-1")
tickets.append("ticket-2")
tickets.append("ticket-3")
print("next up:", tickets[0])
while tickets:
    print("serving", tickets.popleft())      # O(1); list.pop(0) would be O(n)

window = deque()                             # a deque works at both ends
window.append(1); window.append(2); window.appendleft(0)
print(f"{list(window)} first={window.popleft()} last={window.pop()}")
