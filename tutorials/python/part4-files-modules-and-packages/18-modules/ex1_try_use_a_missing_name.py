# Python tutorial, lesson 18: Modules, imports and the __main__ guard
# Example 1, try this change: Use a missing name.
# Learn it step by step on https://learningquiz.in

# expect-error: this version stops with an error on purpose, so you can see the message.

import math
from collections import Counter
from datetime import date, timedelta
import random as rnd


def area(radius):
    return round(math.pi * radius ** 2, 2)


def main():
    print("area:", math.area(2))
    words = "to be or not to be".split()
    print(Counter(words).most_common(2))
    print(date(2026, 1, 31) + timedelta(days=30))
    rnd.seed(1)                       # a fixed seed gives a repeatable sequence
    print(rnd.randint(1, 6) in range(1, 7))
    print("__name__ is", __name__)


if __name__ == "__main__":
    main()
