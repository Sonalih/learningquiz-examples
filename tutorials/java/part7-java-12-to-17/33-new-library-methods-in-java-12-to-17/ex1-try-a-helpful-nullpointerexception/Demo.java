import java.text.NumberFormat;
import java.util.HexFormat;
import java.util.List;
import java.util.Locale;
import java.util.stream.Collectors;
import java.util.stream.Stream;

public class Demo {
    record Stats(long count, double avg) {}
    static String name;                       // null on purpose

    public static void main(String[] args) {
        List<Integer> nums = List.of(4, 8, 15, 16);
        Stats stats = nums.stream().collect(Collectors.teeing(
                Collectors.counting(), Collectors.averagingInt(i -> i), Stats::new));
        System.out.println(stats);

        List<String> names = Stream.of("ann", "bob").map(String::toUpperCase).toList();
        System.out.println(names + ", " + "Hello, %s!".formatted("Duke"));

        List<Object> pairs = Stream.of(1, 2, 3).<Object>mapMulti((n, sink) -> {
            if (n != 2) { sink.accept(n); sink.accept(n * 10); }
        }).toList();
        System.out.println(pairs);

        try {
            System.out.println(name.length());
        } catch (NullPointerException e) {
            System.out.println(e.getMessage());
        }
        System.out.println(HexFormat.of().formatHex(new byte[] {10, (byte) 255}));
        System.out.println(NumberFormat.getCompactNumberInstance(Locale.US, NumberFormat.Style.SHORT).format(12000));
    }
}

// requires Java 17
