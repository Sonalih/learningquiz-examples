import java.util.*;

public class Demo {
    static class Person implements Comparable<Person> {
        final String name;
        final int age;
        Person(String name, int age) { this.name = name; this.age = age; }

        @Override public int compareTo(Person o) { return Integer.compare(age, o.age); }
        @Override public String toString() { return name + "(" + age + ")"; }
    }

    public static void main(String[] args) {
        List<Person> people = new ArrayList<>(List.of(new Person("Cy", 41), new Person("Ann", 30), new Person("Bo", 30)));
        Collections.sort(people);
        System.out.println("natural: " + people);
        System.out.println("tree set size: " + new TreeSet<>(people).size());
        people.sort(Comparator.comparing((Person p) -> p.name));
        System.out.println("by name: " + people);
        people.sort(Comparator.comparingInt((Person p) -> p.age).reversed().thenComparing(p -> p.name));
        System.out.println("oldest first, then name: " + people);
    }
}

// requires Java 17
