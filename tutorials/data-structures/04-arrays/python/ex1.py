data = [None] * 2        # fixed-size storage, like a Java array
size = 0

def add(value):
    global data, size
    if size == len(data):                       # full: allocate a bigger array and copy
        bigger = len(data) + (len(data) >> 1) + 1
        data = data + [None] * (bigger - len(data))
        print("grew to capacity", bigger)
    data[size] = value
    size += 1

for i in range(1, 9):
    add(i * 10)
print(data[:size], "size", size)
items = [10, 20, 30]
items.insert(0, 5)                              # insert at the front shifts every element
print(items, "index 2 =", items[2])
