# A* path search on a city grid: like Dijkstra, but it heads towards the goal first.
# The guess (heuristic) is the Manhattan distance; it never overestimates, so the path is still the shortest.
import heapq

GRID = [
    "S....#....",
    ".##..#.##.",
    ".#...#..#.",
    ".#.###..#.",
    "...#....#G",
    ".#...##...",
]
ROWS, COLS = len(GRID), len(GRID[0])
start = next((r, c) for r in range(ROWS) for c in range(COLS) if GRID[r][c] == "S")
goal = next((r, c) for r in range(ROWS) for c in range(COLS) if GRID[r][c] == "G")


def neighbours(cell):
    r, c = cell
    for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
        if 0 <= nr < ROWS and 0 <= nc < COLS and GRID[nr][nc] != "#":
            yield nr, nc


def search(use_guess):
    guess = (lambda cell: abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])) if use_guess else (lambda cell: 0)
    frontier, came_from, cost, expanded = [(guess(start), 0, start)], {start: None}, {start: 0}, 0
    while frontier:
        _, g, cell = heapq.heappop(frontier)
        if g > cost[cell]:
            continue  # an older, worse entry
        expanded += 1
        if cell == goal:
            break
        for nxt in neighbours(cell):
            if g + 1 < cost.get(nxt, 1 << 30):
                cost[nxt] = g + 1
                came_from[nxt] = cell
                heapq.heappush(frontier, (g + 1 + guess(nxt), g + 1, nxt))
    path, cell = [], goal
    while cell:
        path.append(cell)
        cell = came_from[cell]
    return path[::-1], expanded


path, a_star = search(use_guess=True)
_, dijkstra = search(use_guess=False)
rows = [list(line) for line in GRID]
for r, c in path[1:-1]:
    rows[r][c] = "*"
print("\n".join("".join(row) for row in rows))
print(f"shortest path: {len(path) - 1} moves")
print(f"cells expanded: A* {a_star}, Dijkstra {dijkstra}")
