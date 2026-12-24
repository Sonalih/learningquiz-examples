import java.util.HashSet;
import java.util.List;
import java.util.Set;

public class Demo {
    record Point(int x, int y) {
        double distanceTo(Point other) {
            return Math.hypot(x - other.x, y - other.y);
        }
    }

    record Range(int low, int high) {
        Range {                                        // compact constructor: validate here
            if (low > high) throw new IllegalArgumentException("low " + low + " > high " + high);
        }
        int length() { return high - low; }
    }

    public static void main(String[] args) {
        Point a = new Point(3, 4);
        Point b = new Point(3, 4);
        System.out.println(a + ", x is " + a.x());
        System.out.println("equals: " + a.equals(b) + ", same object: " + (a == b));
        System.out.println("distance from the origin: " + a.distanceTo(new Point(0, 0)));

        Set<Point> seen = new HashSet<>(List.of(a));
        System.out.println("set contains b? " + seen.contains(b));
        System.out.println("range length: " + new Range(9, 2).length());
    }
}

// requires Java 16
// expect-error: this version stops with an error on purpose, so you can see the message.
