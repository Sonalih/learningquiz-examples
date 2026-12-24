import java.util.Locale;

public class Demo {
    sealed interface Shape permits Circle, Square, Rect {}
    record Circle(double radius) implements Shape {}
    record Square(double side) implements Shape {}
    record Rect(double w, double h) implements Shape {}

    static double area(Shape shape) {
        return switch (shape) {
            case Circle c -> Math.PI * c.radius() * c.radius();
            case Square s -> s.side() * s.side();
            case Rect r -> r.w() * r.h();
        };                                   // no default: the compiler checks all three
    }

    static String label(Object o) {
        return switch (o) {
            case String s when s.isBlank() -> "a blank string";
            case String s -> "text of length " + s.length();
            case Integer i when i > 100 -> "a big number";
            case Integer i -> "the number " + i;
            default -> "something else: " + o.getClass().getSimpleName();
        };
    }

    public static void main(String[] args) {
        for (Shape s : new Shape[] { new Circle(1), new Square(2), new Rect(2, 3) }) {
            System.out.printf(Locale.US, "%s -> %.2f%n", s, area(s));
        }
        for (Object o : new Object[] { "tea", " ", 7, 500, 2.5, null }) {
            System.out.println(label(o));
        }
    }
}

// requires Java 21
// expect-error: this version stops with an error on purpose, so you can see the message.
