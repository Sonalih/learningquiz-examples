import java.util.*;

class Demo {
    public static void main(String[] args) {
        String text = "the cat and the dog and the bird";
        Map<String, Integer> counts = new TreeMap<>();          // sorted by key (a red-black tree)
        for (String word : text.split(" ")) counts.merge(word, 1, Integer::sum);
        System.out.println(counts);

        Map<String, Integer> recent = new LinkedHashMap<>();    // keeps insertion order
        recent.put("b", 2); recent.put("a", 1); recent.put("c", 3);
        System.out.println(recent.keySet());

        Set<String> seen = new HashSet<>();
        for (String w : text.split(" ")) if (!seen.add(w)) System.out.println("duplicate: " + w);
        System.out.println(new TreeSet<>(seen));
    }
}
