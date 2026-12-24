# Python tutorial, lesson 15: Dataclasses: classes without the boilerplate
# Example 1, original version.
# Learn it step by step on https://learningquiz.in

# expect-error: this version stops with an error on purpose, so you can see the message.

from dataclasses import dataclass, field


@dataclass(order=True)
class Product:
    price: float
    name: str = "unnamed"
    tags: list = field(default_factory=list, compare=False)


@dataclass(frozen=True)
class Point:
    x: int
    y: int


tea = Product(3.5, "Tea", ["hot"])
jam = Product(4.0, "Jam")
print(tea)
print(tea == Product(3.5, "Tea"), sorted([jam, tea])[0].name)
p = Point(1, 2)
print(p, {p: "start"}[Point(1, 2)])
print(Product("cheap", 2))            # hints are not checked
p.x = 10
