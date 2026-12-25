// Ranked text search, the way search engines start: an inverted index and BM25 scoring.
// BM25 rewards words that are rare across all documents and frequent in this one,
// and stops a long document from winning just by being long.
import java.util.*;
import java.util.stream.Collectors;

public class Bm25Search {

    static final double K1 = 1.5, B = 0.75;
    static final Map<String, String> DOCS = new LinkedHashMap<>();
    static final Map<String, Map<String, Integer>> INDEX = new HashMap<>();  // word -> {doc: count}
    static final Map<String, Integer> LENGTHS = new HashMap<>();
    static double average;

    static List<String> words(String text) {
        List<String> out = new ArrayList<>();
        for (String w : text.toLowerCase().split("[^a-z0-9]+")) if (!w.isEmpty()) out.add(w);
        return out;
    }

    static List<Map.Entry<String, Double>> bm25(String query) {
        Map<String, Double> scores = new HashMap<>();
        for (String w : words(query)) {
            Map<String, Integer> postings = INDEX.getOrDefault(w, Map.of());
            if (postings.isEmpty()) continue;
            double idf = Math.log(1 + (DOCS.size() - postings.size() + 0.5) / (postings.size() + 0.5));
            for (var p : postings.entrySet()) {
                int tf = p.getValue();
                double norm = tf * (K1 + 1) / (tf + K1 * (1 - B + B * LENGTHS.get(p.getKey()) / average));
                scores.merge(p.getKey(), idf * norm, Double::sum);
            }
        }
        List<Map.Entry<String, Double>> ranked = new ArrayList<>(scores.entrySet());
        ranked.sort(Map.Entry.<String, Double>comparingByValue().reversed().thenComparing(Map.Entry.comparingByKey()));
        return ranked;
    }

    public static void main(String[] args) {
        DOCS.put("faq-refunds", "Refunds for late orders. An order that is late by more than 45 minutes gets a full refund.");
        DOCS.put("faq-allergens", "Allergens: the pad thai contains peanuts. The falafel wrap contains sesame.");
        DOCS.put("faq-delivery", "Delivery hours are 11:30 to 14:30. Late orders are rare; riders track every order.");
        DOCS.put("faq-veg", "Vegetarian dishes: falafel wrap, jacket potato and dal. All vegetarian dishes are marked.");
        for (var doc : DOCS.entrySet()) {
            List<String> tokens = words(doc.getValue());
            LENGTHS.put(doc.getKey(), tokens.size());
            for (String w : tokens) INDEX.computeIfAbsent(w, x -> new LinkedHashMap<>()).merge(doc.getKey(), 1, Integer::sum);
        }
        average = LENGTHS.values().stream().mapToInt(Integer::intValue).average().orElse(1);

        System.out.println("index entry for late: " + INDEX.get("late").entrySet().stream()
                .map(e -> e.getKey() + "=" + e.getValue()).collect(Collectors.joining(", ")));
        for (String query : List.of("late order refund", "does the pad thai have peanuts", "vegetarian", "wifi password")) {
            List<Map.Entry<String, Double>> hits = bm25(query);
            String shown = hits.stream().limit(2).map(e -> String.format("%s (%.2f)", e.getKey(), e.getValue()))
                    .collect(Collectors.joining(", "));
            System.out.printf("%-32s -> %s%n", query, shown.isEmpty() ? "no results" : shown);
        }
    }
}
