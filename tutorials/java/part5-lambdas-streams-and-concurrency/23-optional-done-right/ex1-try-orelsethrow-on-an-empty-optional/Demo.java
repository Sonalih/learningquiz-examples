import java.util.*;

public class Demo {
    static Optional<String> findEmail(int id) {
        return id == 1 ? Optional.of("  ada@example.com ") : Optional.empty();
    }

    static String slowDefault() {
        System.out.println("(computing the default...)");
        return "no email";
    }

    public static void main(String[] args) {
        String shown = findEmail(1).map(String::trim).filter(s -> !s.isEmpty()).orElse("no email on file");
        System.out.println(shown);
        System.out.println(findEmail(2).map(String::trim).orElse("no email on file"));
        System.out.println(findEmail(2).isEmpty());

        System.out.println("orElse:    " + findEmail(1).orElse(slowDefault()));
        System.out.println("orElseGet: " + findEmail(1).orElseGet(Demo::slowDefault));
        findEmail(2).orElseThrow();
    }
}

// requires Java 17
// expect-error: this version stops with an error on purpose, so you can see the message.
