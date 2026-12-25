// A RAG prompt: find the most relevant handbook passages, then build a prompt
// that tells the model to answer ONLY from them, cite them, and say when it does not know.
import java.util.*;

public class RagPrompt {

    static final List<String> HANDBOOK = List.of(
            "Refunds: an order more than 45 minutes late gets a full refund.",
            "Allergens: the pad thai contains peanuts; the falafel wrap contains sesame.",
            "Delivery hours: 11:30 to 14:30, Monday to Friday.",
            "Vegetarian dishes: falafel wrap, jacket potato and dal.");
    static final Set<String> STOP = Set.of("the", "a", "an", "is", "are", "my", "do", "does", "in", "of", "to",
            "and", "i", "you", "what", "any");

    static Set<String> words(String text) {
        Set<String> out = new HashSet<>();
        for (String w : text.toLowerCase().split("[^a-z0-9]+")) if (!w.isEmpty() && !STOP.contains(w)) out.add(w);
        return out;
    }

    static List<Integer> retrieve(String question, int k) {
        Set<String> q = words(question);
        List<int[]> scored = new ArrayList<>();  // {score, passage index}
        for (int i = 0; i < HANDBOOK.size(); i++) {
            Set<String> common = new HashSet<>(q);
            common.retainAll(words(HANDBOOK.get(i)));
            scored.add(new int[] {common.size(), i});
        }
        scored.sort((a, b) -> a[0] != b[0] ? b[0] - a[0] : a[1] - b[1]);
        List<Integer> hits = new ArrayList<>();
        for (int[] s : scored.subList(0, k)) if (s[0] > 0) hits.add(s[1]);
        return hits;
    }

    static String ragPrompt(String question) {
        List<Integer> hits = retrieve(question, 2);
        StringBuilder sources = new StringBuilder();
        for (int n = 0; n < hits.size(); n++) {
            if (n > 0) sources.append("\n");
            sources.append("[").append(n + 1).append("] ").append(HANDBOOK.get(hits.get(n)));
        }
        return "Answer the question using ONLY the sources below. Cite them like [1].\n"
                + "If the sources do not contain the answer, reply exactly: I don't know.\n\n"
                + "Sources:\n" + (hits.isEmpty() ? "(no matching passages)" : sources) + "\n\n"
                + "Question: " + question + "\nAnswer:";
    }

    public static void main(String[] args) {
        for (String question : List.of("Does the pad thai have peanuts?", "What is the wifi password?")) {
            System.out.println("=".repeat(60));
            System.out.println(ragPrompt(question));
        }
    }
}
