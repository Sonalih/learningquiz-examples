// Vector search: turn texts into vectors, then find the nearest ones by cosine similarity.
// This is what a vector database does for RAG. Real systems use an embedding model;
// here each vector simply counts a few food words, so you can see every number.
// Features: spicy, sweet, rice, bread, paneer, lentil
import java.util.*;
import java.util.stream.Collectors;

public class VectorSearch {

    record Hit(double score, String name) {}

    static final Map<String, double[]> DISHES = new LinkedHashMap<>();

    static double cosine(double[] a, double[] b) {
        double dot = 0, na = 0, nb = 0;
        for (int i = 0; i < a.length; i++) {
            dot += a[i] * b[i];
            na += a[i] * a[i];
            nb += b[i] * b[i];
        }
        return dot / (Math.sqrt(na) * Math.sqrt(nb));
    }

    static List<Hit> nearest(double[] query, int k) {
        // A small min-heap keeps only the best k while scanning, instead of sorting everything
        Comparator<Hit> order = Comparator.comparingDouble(Hit::score).thenComparing(Hit::name);
        PriorityQueue<Hit> best = new PriorityQueue<>(order);
        for (var dish : DISHES.entrySet()) {
            best.add(new Hit(cosine(query, dish.getValue()), dish.getKey()));
            if (best.size() > k) best.poll();
        }
        List<Hit> out = new ArrayList<>(best);
        out.sort(order.reversed());
        out.removeIf(h -> h.score() <= 0);  // 0 means nothing in common
        return out;
    }

    public static void main(String[] args) {
        DISHES.put("paneer tikka", new double[] {3, 0, 0, 0, 3, 0});
        DISHES.put("dal makhani", new double[] {1, 0, 0, 0, 0, 3});
        DISHES.put("veg biryani", new double[] {2, 0, 3, 0, 0, 0});
        DISHES.put("gulab jamun", new double[] {0, 3, 0, 0, 0, 0});
        DISHES.put("paneer paratha", new double[] {1, 0, 0, 3, 2, 0});
        DISHES.put("khichdi", new double[] {0, 0, 2, 0, 0, 2});

        System.out.printf("cosine of same direction: %.2f | nothing in common: %.2f%n",
                cosine(new double[] {1, 2}, new double[] {2, 4}), cosine(new double[] {1, 0}, new double[] {0, 1}));
        Map<String, double[]> queries = new LinkedHashMap<>();
        queries.put("something spicy with paneer", new double[] {2, 0, 0, 0, 2, 0});
        queries.put("rice and lentils", new double[] {0, 0, 1, 0, 0, 1});
        queries.put("a sweet", new double[] {0, 1, 0, 0, 0, 0});
        for (var q : queries.entrySet()) {
            String top = nearest(q.getValue(), 2).stream()
                    .map(h -> String.format("%s (%.2f)", h.name(), h.score())).collect(Collectors.joining(", "));
            System.out.printf("%-28s -> %s%n", q.getKey(), top);
        }
    }
}
