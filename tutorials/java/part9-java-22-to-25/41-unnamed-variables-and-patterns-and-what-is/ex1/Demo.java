import java.util.List;

public class Demo {
    record Point(int x, int y) {}
    sealed interface Shape permits Circle, Square, Rect {}
    record Circle(double r) implements Shape {}
    record Square(double side) implements Shape {}
    record Rect(double w, double h) implements Shape {}

    static int parse(String text) {
        try {
            return Integer.parseInt(text);
        } catch (NumberFormatException _) {              // the exception object is never used
            return -1;
        }
    }

    static String kind(Shape shape) {
        return switch (shape) {
            case Circle _ -> "round";
            case Square _, Rect _ -> "angular";
        };
    }

    public static void main(String[] args) {
        System.out.println(parse("42") + " and " + parse("forty-two"));
        int sold = 0;
        for (var _ : List.of("t1", "t2", "t3")) sold++;
        System.out.println("tickets sold: " + sold);
        System.out.println(kind(new Circle(1)) + ", " + kind(new Rect(1, 2)));
        Object o = new Point(5, 8);
        if (o instanceof Point(int x, _)) {
            System.out.println("x is " + x);
        }
    }
}

// requires Java 25
