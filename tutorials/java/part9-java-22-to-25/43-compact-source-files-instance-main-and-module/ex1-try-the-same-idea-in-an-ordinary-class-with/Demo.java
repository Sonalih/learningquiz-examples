import module java.base;

public class Demo {
    public static void main(String[] args) {
        Map<String, List<String>> byInitial = new TreeMap<>();
        for (String w : List.of("apple", "avocado", "banana")) {
            byInitial.computeIfAbsent(w.substring(0, 1), k -> new ArrayList<>()).add(w);
        }
        System.out.println(byInitial);
    }
}

// requires Java 25
