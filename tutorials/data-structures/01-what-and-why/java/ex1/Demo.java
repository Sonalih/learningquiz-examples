import java.util.*;

class Demo {
    public static void main(String[] args) {
        List<String> list = new ArrayList<>(List.of("ann", "bob", "ann", "cy"));
        Set<String> set = new LinkedHashSet<>(list);
        Map<String, Integer> visits = new TreeMap<>();
        for (String name : list) visits.merge(name, 1, Integer::sum);
        System.out.println("list: " + list + " size " + list.size());
        System.out.println("set:  " + set + " size " + set.size());
        System.out.println("map:  " + visits);
        System.out.println("is cy known? " + set.contains("cy"));
    }
}
