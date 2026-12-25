# Linear search vs binary search: count the comparisons, not the seconds.
prices = list(range(5, 100_005, 5))  # 20,000 sorted prices: 5, 10, ..., 100000


def linear_search(items, target):
    steps = 0
    for i, value in enumerate(items):
        steps += 1
        if value == target:
            return i, steps
    return -1, steps


def binary_search(items, target):
    lo, hi, steps = 0, len(items) - 1, 0
    while lo <= hi:
        steps += 1
        mid = (lo + hi) // 2
        if items[mid] == target:
            return mid, steps
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1, steps


def first_at_least(items, target):
    """Lower bound: the first position whose value is >= target (where target would be inserted)."""
    lo, hi = 0, len(items)
    while lo < hi:
        mid = (lo + hi) // 2
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


for target in [5, 50_000, 100_000, 7]:
    li, ls = linear_search(prices, target)
    bi, bs = binary_search(prices, target)
    print(f"find {target:>6}: linear -> index {li:>6} in {ls:>6} steps | binary -> index {bi:>6} in {bs:>2} steps")
budget = 333
pos = first_at_least(prices, budget)
print(f"first price >= {budget}: {prices[pos]} at index {pos}")
print("binary search needs sorted data; log2(20000) is about 14.3, so at most 15 steps")
