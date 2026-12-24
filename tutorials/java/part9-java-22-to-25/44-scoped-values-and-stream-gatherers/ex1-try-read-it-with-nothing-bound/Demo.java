import java.util.stream.Gatherers;
import java.util.stream.Stream;

public class Demo {
    static final ScopedValue<String> USER = ScopedValue.newInstance();

    static void audit(String action) {                     // deep inside the call chain
        System.out.println(USER.get() + " did " + action);
    }

    static void process(String order) {
        audit("opened " + order);
        ScopedValue.where(USER, "admin").run(() -> audit("rebound for a moment"));
        audit("closed " + order);
    }

    public static void main(String[] args) {
        ScopedValue.where(USER, "ada").run(() -> process("order-1"));
        System.out.println("bound outside? " + USER.isBound());
        audit("too early");

        System.out.println(Stream.of(1, 2, 3, 4, 5).gather(Gatherers.windowFixed(2)).toList());
        System.out.println(Stream.of(1, 2, 3, 4, 5).gather(Gatherers.windowSliding(3)).toList());
        System.out.println(Stream.of(1, 2, 3, 4).gather(Gatherers.scan(() -> 0, Integer::sum)).toList());
    }
}

// requires Java 25
// expect-error: this version stops with an error on purpose, so you can see the message.
