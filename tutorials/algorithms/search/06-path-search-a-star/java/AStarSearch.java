// A* path search on a city grid: like Dijkstra, but it heads towards the goal first.
// The guess (heuristic) is the Manhattan distance; it never overestimates, so the path is still the shortest.
import java.util.*;

public class AStarSearch {

    static final String[] GRID = {
        "S....#....",
        ".##..#.##.",
        ".#...#..#.",
        ".#.###..#.",
        "...#....#G",
        ".#...##...",
    };
    static final int ROWS = GRID.length, COLS = GRID[0].length();
    static int[] start, goal;
    static int expanded;

    static int guess(int r, int c, boolean use) {
        return use ? Math.abs(r - goal[0]) + Math.abs(c - goal[1]) : 0;
    }

    static List<int[]> search(boolean useGuess) {
        // queue entries: {f = cost + guess, cost, row, col}, smallest f first (then cost, row, col)
        PriorityQueue<int[]> frontier = new PriorityQueue<>(Comparator.<int[]>comparingInt(e -> e[0])
                .thenComparingInt(e -> e[1]).thenComparingInt(e -> e[2]).thenComparingInt(e -> e[3]));
        int[][] cost = new int[ROWS][COLS];
        for (int[] row : cost) Arrays.fill(row, Integer.MAX_VALUE);
        int[][][] cameFrom = new int[ROWS][COLS][];
        cost[start[0]][start[1]] = 0;
        frontier.add(new int[] {guess(start[0], start[1], useGuess), 0, start[0], start[1]});
        expanded = 0;
        int[][] moves = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};
        while (!frontier.isEmpty()) {
            int[] e = frontier.poll();
            int g = e[1], r = e[2], c = e[3];
            if (g > cost[r][c]) continue;  // an older, worse entry
            expanded++;
            if (r == goal[0] && c == goal[1]) break;
            for (int[] m : moves) {
                int nr = r + m[0], nc = c + m[1];
                if (nr < 0 || nr >= ROWS || nc < 0 || nc >= COLS || GRID[nr].charAt(nc) == '#') continue;
                if (g + 1 < cost[nr][nc]) {
                    cost[nr][nc] = g + 1;
                    cameFrom[nr][nc] = new int[] {r, c};
                    frontier.add(new int[] {g + 1 + guess(nr, nc, useGuess), g + 1, nr, nc});
                }
            }
        }
        LinkedList<int[]> path = new LinkedList<>();
        for (int[] cell = goal; cell != null; cell = cameFrom[cell[0]][cell[1]]) path.addFirst(cell);
        return path;
    }

    public static void main(String[] args) {
        for (int r = 0; r < ROWS; r++)
            for (int c = 0; c < COLS; c++) {
                if (GRID[r].charAt(c) == 'S') start = new int[] {r, c};
                if (GRID[r].charAt(c) == 'G') goal = new int[] {r, c};
            }
        List<int[]> path = search(true);
        int aStar = expanded;
        search(false);
        int dijkstra = expanded;
        char[][] rows = new char[ROWS][];
        for (int r = 0; r < ROWS; r++) rows[r] = GRID[r].toCharArray();
        for (int[] cell : path.subList(1, path.size() - 1)) rows[cell[0]][cell[1]] = '*';
        for (char[] row : rows) System.out.println(new String(row));
        System.out.println("shortest path: " + (path.size() - 1) + " moves");
        System.out.println("cells expanded: A* " + aStar + ", Dijkstra " + dijkstra);
    }
}
