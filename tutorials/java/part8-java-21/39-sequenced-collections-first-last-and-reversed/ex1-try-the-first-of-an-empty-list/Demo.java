import java.util.*;

public class Demo {
    public static void main(String[] args) {
        List<String> list = new ArrayList<>(List.of("b", "c"));
        list.addFirst("a");
        list.addLast("d");
        System.out.println(list + ", first " + list.getFirst() + ", last " + list.getLast());

        List<String> newestFirst = list.reversed();          // a view, not a copy
        list.add("e");
        System.out.println("reversed view: " + newestFirst);

        LinkedHashSet<String> tags = new LinkedHashSet<>(List.of("x", "y", "z"));
        tags.addFirst("z");                                  // z moves to the front
        System.out.println(tags);
        System.out.println(new ArrayList<String>().getFirst());

        LinkedHashMap<String, Integer> scores = new LinkedHashMap<>();
        scores.put("bo", 2);
        scores.putFirst("al", 1);
        System.out.println(scores + ", last entry " + scores.lastEntry());
    }
}

// requires Java 21
// expect-error: this version stops with an error on purpose, so you can see the message.
