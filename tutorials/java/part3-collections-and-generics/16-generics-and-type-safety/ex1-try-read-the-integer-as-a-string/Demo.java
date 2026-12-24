import java.util.*;

public class Demo {
    static class Box<T> {
        private final T value;
        Box(T value) { this.value = value; }
        T get() { return value; }
    }

    static <T extends Comparable<T>> T biggest(List<T> items) {
        T best = items.get(0);
        for (T item : items) if (item.compareTo(best) > 0) best = item;
        return best;
    }

    static double total(List<? extends Number> numbers) {
        double sum = 0;
        for (Number n : numbers) sum += n.doubleValue();
        return sum;
    }

    @SuppressWarnings({"rawtypes", "unchecked"})
    public static void main(String[] args) {
        Box<String> box = new Box<>("tea");
        String s = box.get();
        System.out.println(s + " " + biggest(List.of(3, 9, 4)) + " " + biggest(List.of("pear", "apple")));
        System.out.println(total(List.of(1, 2.5, 3L)));

        List raw = new ArrayList<String>();
        raw.add(42);
        List<String> names = raw;
        System.out.println("stored without complaint: " + raw);
        String first = names.get(0);
    }
}

// requires Java 17
// expect-error: this version stops with an error on purpose, so you can see the message.
