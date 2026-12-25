def java_hash(s):                               # Java's String.hashCode, as a signed 32-bit int
    h = 0
    for ch in s:
        h = (31 * h + ord(ch)) & 0xFFFFFFFF
    return h

def index(key, capacity):
    h = java_hash(key)
    h ^= h >> 16                                # spread the high bits into the low bits
    return (capacity - 1) & h                   # pick a bucket

buckets = [[] for _ in range(8)]
for key in ("cat", "dog", "owl", "Aa", "BB"):
    buckets[index(key, 8)].append(key)          # chaining: colliding keys share a bucket
for i, chain in enumerate(buckets):
    if chain:
        print("bucket", i, chain)
print("hash(Aa)=%d hash(BB)=%d" % (java_hash("Aa"), java_hash("BB")))
