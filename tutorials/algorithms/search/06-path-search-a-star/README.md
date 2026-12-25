# Path search: A*

The shortest route across a city grid. A* uses a distance guess to look at fewer cells than Dijkstra and still finds the shortest path.

The Java and Python versions do the same thing and print the same output.

```bash
cd java
java AStarSearch.java
```

```bash
cd python
python example.py
```

What you should see (both):

```text
S....#....
*##..#.##.
*#...#..#.
*#.###..#.
***#****#G
.#***##***
shortest path: 17 moves
cells expanded: A* 31, Dijkstra 36
```
