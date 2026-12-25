// Prompt templates and few-shot examples: build the prompt with code, not by hand.
// A template keeps the instructions the same every time; examples show the model the exact answer format.
import java.util.ArrayList;
import java.util.List;

public class FewShotPrompt {

    static final String INSTRUCTIONS = "Sort the customer message into one label: REFUND, ALLERGEN, DELIVERY or OTHER.\n"
            + "Answer with the label only.";
    static final String[][] EXAMPLES = {
        {"My order came 1 hour late, I want my money back", "REFUND"},
        {"Does the falafel wrap have sesame?", "ALLERGEN"},
        {"Where is my rider?", "DELIVERY"},
    };

    static String buildPrompt(String message, int shots) {
        List<String> parts = new ArrayList<>(List.of(INSTRUCTIONS, ""));
        for (int i = 0; i < shots; i++) {
            parts.add("Message: " + EXAMPLES[i][0]);
            parts.add("Label: " + EXAMPLES[i][1]);
            parts.add("");
        }
        parts.add("Message: " + message.strip());
        parts.add("Label:");
        return String.join("\n", parts);
    }

    public static void main(String[] args) {
        String message = "  is there peanut in the pad thai??  ";
        for (int shots : new int[] {0, 3}) {
            String prompt = buildPrompt(message, shots);
            System.out.println("----- " + shots + "-shot prompt (" + prompt.length() + " characters) -----");
            System.out.println(prompt);
        }
        System.out.println("-----");
        System.out.println("Few-shot costs more characters, but the model copies the format: one word, from our list.");
    }
}
