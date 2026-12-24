public class Demo {
    public static void main(String[] args) {
        Shape[] shapes = {new Circle(1), new Rect(2, 3)};
        for (Shape s : shapes) System.out.println(s.describe());
    }
}

interface Shape {
    double area();
    String name();
    default String describe() { return name() + " with area " + String.format("%.2f", area()); }
}

abstract class Base implements Shape {
    public String name() { return getClass().getSimpleName(); }
}

class Circle extends Base {
    private final double r;
    Circle(double r) { this.r = r; }
    public double area() { return Math.PI * r * r; }
}

class Rect extends Base {
    private final double w, h;
    Rect(double w, double h) { this.w = w; this.h = h; }
    public double area() { return w * h; }
    @Override public String describe() { return "Rectangle " + w + "x" + h + ", area " + area(); }
}

// requires Java 17
