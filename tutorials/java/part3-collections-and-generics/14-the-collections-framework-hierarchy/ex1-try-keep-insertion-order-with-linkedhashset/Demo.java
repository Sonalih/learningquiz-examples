import java.util.*;

public class Demo {
    public static void main(String[] args) {
        List<String> list = new ArrayList<>(List.of("red", "green", "red", "blue"));
        Set<String> set = new LinkedHashSet<>(list);
        Map<String, Integer> counts = new TreeMap<>();
        for (String s : list) counts.merge(s, 1, Integer::sum);

        Deque<String> stack = new ArrayDeque<>();
        Queue<String> queue = new ArrayDeque<>();
        for (String s : list) {
            stack.push(s);
            queue.add(s);
        }
        System.out.println("list  " + list);
        System.out.println("set   " + set);
        System.out.println("map   " + counts);
        System.out.println("stack pop: " + stack.pop() + ", queue poll: " + queue.poll());
    }
}

// requires Java 17
