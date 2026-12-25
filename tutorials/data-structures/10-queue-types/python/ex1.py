import heapq
import queue
import threading
from collections import deque


class Ring:                                                 # circular queue: fixed size, the indexes wrap around
    def __init__(self, capacity):
        self.a, self.head, self.size = [0] * capacity, 0, 0

    def offer(self, x):
        if self.size == len(self.a):
            return False                                    # full: refuse instead of growing
        self.a[(self.head + self.size) % len(self.a)] = x
        self.size += 1
        return True

    def poll(self):
        x = self.a[self.head]
        self.head = (self.head + 1) % len(self.a)           # wrap around to the start of the array
        self.size -= 1
        return x


ring = Ring(3)
a, b, c, d = ring.offer(1), ring.offer(2), ring.offer(3), ring.offer(4)
print("ring offers 1..4:", str(a).lower(), str(b).lower(), str(c).lower(), str(d).lower())      # the 4th is refused
first = ring.poll()
five = ring.offer(5)                                        # reuses the freed slot at the start of the array
print(f"poll {first}, offer 5: {str(five).lower()}, then {ring.poll()} {ring.poll()} {ring.poll()}")

dq = deque()                                                # double-ended: add and remove at both ends
dq.appendleft("b"); dq.appendleft("a"); dq.append("c")
print("deque", list(dq), "pop", dq.pop(), "popleft", dq.popleft())

tasks = []                                                  # priority queue: a heap, shortest name first
for name in ["backup-job", "fix", "deploy"]:
    heapq.heappush(tasks, (len(name), name))
print("priority order:", " ".join(heapq.heappop(tasks)[1] for _ in range(3)))

jobs = queue.Queue(maxsize=2)                               # producer blocks when full, consumer when empty


def produce():
    for i in range(1, 6):
        jobs.put(i)
    jobs.put(-1)


producer = threading.Thread(target=produce)
producer.start()
total = 0
while (x := jobs.get()) != -1:
    total += x
producer.join()
print("consumer total:", total)
