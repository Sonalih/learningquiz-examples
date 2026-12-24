import java.util.function.BiFunction;

public class Demo {
    private int secret = 42;

    class Inner {                                   // Inner and Demo are nestmates in Java 11
        int peek() { return secret; }               // reads a private field directly
    }

    public static void main(String[] args) {
        String who = args.length > 0 ? args[0] : "world";
        BiFunction<Integer, Integer, Integer> add = (var a, var b) -> a + b;   // var in a lambda
        System.out.println("Hello, " + who + " " + add.apply(2, 3));

        Demo outer = new Demo();
        Demo.Inner inner = outer.new Inner();
        System.out.println("inner sees " + inner.peek());
        System.out.println("nest host: " + Inner.class.getNestHost().getSimpleName()
                + ", nestmates: " + Demo.class.isNestmateOf(Inner.class));
    }
}

// requires Java 11
