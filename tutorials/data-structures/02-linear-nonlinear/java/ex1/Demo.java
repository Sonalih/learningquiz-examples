import java.util.*;

class Demo {
    static class Person {                                       // a tree node: one parent, many children
        final String name;
        final List<Person> reports = new ArrayList<>();
        Person(String name) { this.name = name; }
    }

    static void print(Person p, int depth) {
        System.out.println("  ".repeat(depth) + p.name);
        for (Person r : p.reports) print(r, depth + 1);
    }

    public static void main(String[] args) {
        // LINEAR: every item has at most one next item, so there is exactly one way to walk it
        List<String> line = List.of("Ann", "Bo", "Cy", "Di");
        System.out.println("linear: " + String.join(" -> ", line));

        // NON-LINEAR, a tree: one parent but many children, so a walk has to choose a branch
        Person ann = new Person("Ann"), bo = new Person("Bo"), cy = new Person("Cy"), di = new Person("Di"), ed = new Person("Ed");
        ann.reports.addAll(List.of(bo, cy));
        bo.reports.addAll(List.of(di, ed));
        System.out.println("tree:");
        print(ann, 1);

        // NON-LINEAR, a graph: many neighbours in any direction, and cycles are allowed
        Map<String, List<String>> friends = new LinkedHashMap<>();
        friends.put("Ann", List.of("Bo", "Cy"));
        friends.put("Bo", List.of("Ann", "Di"));
        friends.put("Cy", List.of("Ann", "Di"));
        friends.put("Di", List.of("Bo", "Cy"));
        System.out.println("graph:");
        friends.forEach((who, list) -> System.out.println("  " + who + " knows " + list));
    }
}
