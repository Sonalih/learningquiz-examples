public class Demo {
    static class Point {
        int x, y;
        Point(int x, int y) { this.x = x; this.y = y; }
    }

    static void moveRight(Point p) { p.x += 10; }
    static void replace(Point p) { p = new Point(0, 0); }
    static void bump(int n) { n++; }

    public static void main(String[] args) {
        Point a = new Point(1, 2);
        Point b = new Point(a.x, a.y);
        b.x = 99;
        System.out.println("a.x = " + a.x);

        moveRight(a);
        replace(a);
        int n = 5;
        bump(n);
        System.out.println("after the calls: a.x = " + a.x + ", n = " + n);
    }
}

// requires Java 17
