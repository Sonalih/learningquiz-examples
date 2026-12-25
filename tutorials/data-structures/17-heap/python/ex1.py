import heapq

min_heap = []                                   # a list used as a heap: smallest element first
for x in (42, 7, 19, 3, 25):
    heapq.heappush(min_heap, x)
order = []
while min_heap:
    order.append(heapq.heappop(min_heap))
print("in priority order:", *order)

scores = [55, 91, 12, 78, 66, 99, 31, 84]
top3 = []                                       # keeps the 3 largest seen so far
for s in scores:
    heapq.heappush(top3, s)
    if len(top3) > 3:
        heapq.heappop(top3)                     # drop the smallest of the four
print("top 3 scores:", sorted(top3, reverse=True))
print(heapq.nlargest(3, scores))                # the library shortcut
