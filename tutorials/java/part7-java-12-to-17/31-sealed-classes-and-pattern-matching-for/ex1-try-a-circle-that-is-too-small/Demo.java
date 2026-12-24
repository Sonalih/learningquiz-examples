import java.util.Locale;

public class Demo {
    sealed interface Shape permits Circle, Square, Rect {}
    record Circle(double radius) implements Shape {}
    record Square(double side) implements Shape {}
    record Rect(double w, double h) implements Shape {}

    static double area(Shape shape) {
        if (shape instanceof Circle c) {
            return Math.PI * c.radius() * c.radius();
        } else if (shape instanceof Square s) {
            return s.side() * s.side();
        } else if (shape instanceof Rect r) {
            return r.w() * r.h();
        }
        throw new IllegalStateException("Unknown shape: " + shape);
    }

    public static void main(String[] args) {
        Shape[] shapes = { new Circle(0.25), new Square(2), new Rect(2, 3) };
        for (Shape s : shapes) {
            System.out.printf(Locale.US, "%s has area %.2f%n", s, area(s));
        }
        Object o = shapes[0];
        if (o instanceof Circle c && c.radius() > 0.5) {
            System.out.println("a big enough circle: " + c.radius());
        }
    }
}

// requires Java 17
