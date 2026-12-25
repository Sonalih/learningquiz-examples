for n in (10, 100, 1000):
    linear = sum(1 for _ in range(n))                            # one pass
    quadratic = sum(1 for _ in range(n) for _ in range(n))       # a loop inside a loop
    halvings, x = 0, n
    while x > 1:                                                 # halve the problem each time
        x //= 2
        halvings += 1
    print(f"n={n}  halving={halvings}  one loop={linear}  nested loops={quadratic}")
