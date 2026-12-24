import java.util.*;
import java.util.stream.*;

public class Demo {
    public static void main(String[] args) {
        List<String> words = List.of("apple", "fig", "banana", "kiwi", "plum", "cherry");

        List<String> shortUpper = words.stream()
                .filter(w -> w.length() <= 4)
                .map(String::toUpperCase)
                .sorted()
                .collect(Collectors.toList());
        System.out.println(shortUpper);

        Map<Integer, List<String>> byLength = words.stream().collect(Collectors.groupingBy(String::length));
        System.out.println(byLength);
        System.out.println(words.stream().collect(Collectors.joining(", ", "[", "]")));
        System.out.println(words.stream().mapToInt(String::length).sum());

        Stream<String> once = words.stream();
        once.forEach(w -> { });
        once.count();
    }
}

// requires Java 17
// expect-error: this version stops with an error on purpose, so you can see the message.
