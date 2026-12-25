class Person:                                       # a tree node: one parent, many children
    def __init__(self, name):
        self.name, self.reports = name, []


def show(p, depth):
    print("  " * depth + p.name)
    for r in p.reports:
        show(r, depth + 1)


# LINEAR: every item has at most one next item, so there is exactly one way to walk it
line = ["Ann", "Bo", "Cy", "Di"]
print("linear:", " -> ".join(line))

# NON-LINEAR, a tree: one parent but many children, so a walk has to choose a branch
ann, bo, cy, di, ed = (Person(n) for n in ["Ann", "Bo", "Cy", "Di", "Ed"])
ann.reports = [bo, cy]
bo.reports = [di, ed]
print("tree:")
show(ann, 1)

# NON-LINEAR, a graph: many neighbours in any direction, and cycles are allowed
friends = {"Ann": ["Bo", "Cy"], "Bo": ["Ann", "Di"], "Cy": ["Ann", "Di"], "Di": ["Bo", "Cy"]}
print("graph:")
for who, lst in friends.items():
    print(f"  {who} knows {lst}")
