import java.util.*;
import java.util.function.*;

public class Demo {
    public static void main(String[] args) {
        Function<String, Integer> length = String::length;
        Predicate<String> blank = String::isBlank;
        Consumer<String> printer = System.out::println;
        Supplier<List<String>> factory = ArrayList::new;

        List<String> input = List.of("Ana", " ", "Raj", "");
        input.stream().filter(Predicate.not(blank)).forEach(printer);
        System.out.println(length.apply("lambda") + " " + factory.get());

        BinaryOperator<Integer> add = (a, b) -> a + b;
        System.out.println(add.apply(2, 3));

        int base = 10;
        Function<Integer, Integer> plusBase = n -> n + base;
        System.out.println(plusBase.apply(5));
        List<String> names = new ArrayList<>(List.of("kiwi", "fig", "banana"));
        names.sort(Comparator.comparing(String::length));
        System.out.println(names);
    }
}

// requires Java 17
