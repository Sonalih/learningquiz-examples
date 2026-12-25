import java.util.*;

class Demo {
    public static void main(String[] args) {
        String[] words = {"tea", "ten", "bee", "bat", "tap", "bit"};
        Map<Character, List<String>> byFirst = new TreeMap<>();
        for (String w : words) byFirst.computeIfAbsent(w.charAt(0), k -> new ArrayList<>()).add(w);
        System.out.println(byFirst);
        System.out.println(byFirst.getOrDefault('z', List.of()));
    }
}
