public class Demo {
    record Point(int x, int y) {}
    record Line(Point from, Point to) {}
    record Circle(double r) {}
    record Box(Object value) {}

    static String describe(Object o) {
        return switch (o) {
            case null -> "nothing";
            case Line(Point(var x1, var y1), Point(var x2, var y2)) when x1 == x2 -> "vertical line at x=" + x1;
            case Line(Point a, Point b) -> "line from " + a + " to " + b;
            case Circle(double r) when r > 100 -> "huge circle";
            case Circle(double r) -> "circle of radius " + r;
            case Box(String s) -> "a box holding the text " + s;
            case Box(var v) -> "a box holding " + v;
            default -> "something else";
        };
    }

    public static void main(String[] args) {
        Object[] things = {
            new Line(new Point(1, 1), new Point(1, 5)), new Line(new Point(0, 0), new Point(3, 4)),
            new Circle(500), new Circle(2), new Box("hi"), new Box(42), "plain", null
        };
        for (Object o : things) {
            System.out.println(describe(o));
        }
        Object o = new Point(2, 9);
        if (o instanceof Point(int x, int y) && x < y) {
            System.out.println("above the diagonal: " + x + "," + y);
        }
    }
}

// requires Java 21
