import java.util.*;

public class Demo {
    public static void main(String[] args) {
        List<String> cart = new ArrayList<>();
        cart.add("jam");
        cart.add("honey");
        cart.add("jam");
        System.out.println(cart + ", second item: " + cart.get(1));

        Set<String> unique = new LinkedHashSet<>(cart);
        System.out.println(unique + ", added jam again? " + unique.add("jam"));

        Map<String, Integer> stock = new HashMap<>();
        stock.put("tea", 5);
        stock.put("tea", 7);
        System.out.println("tea " + stock.get("tea") + ", coffee " + stock.getOrDefault("coffee", 0));

        Map<String, List<String>> byLetter = new TreeMap<>();
        for (String item : cart) byLetter.computeIfAbsent(item.substring(0, 1), k -> new ArrayList<>()).add(item);
        System.out.println(byLetter);
    }
}

// requires Java 17
