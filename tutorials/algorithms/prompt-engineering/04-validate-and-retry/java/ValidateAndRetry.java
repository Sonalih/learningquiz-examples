// Never trust a model's output blindly: pull out the JSON, check it, and retry with the error.
// The "model" here is a stand-in that answers badly first, then correctly,
// so the example runs with no API key. The checking code is what you would use for real.
// (Real Java code would parse JSON with Jackson; a tiny parser for flat objects keeps this one file.)
import java.util.*;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class ValidateAndRetry {

    static final Iterator<String> REPLIES = List.of(
            "Sure! Here is the order: {\"item\": \"pad thai\", \"quantity\": \"two\"}",
            "Sorry about that. {\"item\": \"pad thai\", \"quantity\": 2, \"notes\": \"no peanuts\"}").iterator();

    static String fakeModel(String prompt) {
        return REPLIES.next();
    }

    /** Values become String (quoted) or Long (a whole number). */
    static Map<String, Object> extractJson(String reply) {
        int start = reply.indexOf('{'), end = reply.lastIndexOf('}');
        if (start < 0 || end < start) throw new IllegalArgumentException("no JSON object in the reply");
        Map<String, Object> out = new LinkedHashMap<>();
        Matcher m = Pattern.compile("\"(\\w+)\"\\s*:\\s*(\"([^\"]*)\"|-?\\d+)").matcher(reply.substring(start, end + 1));
        while (m.find()) out.put(m.group(1), m.group(3) != null ? m.group(3) : (Object) Long.parseLong(m.group(2)));
        return out;
    }

    static List<String> check(Map<String, Object> order) {
        List<String> problems = new ArrayList<>();
        if (!(order.get("item") instanceof String s) || s.isEmpty()) problems.add("item must be a non-empty string");
        if (!(order.get("quantity") instanceof Long q) || q < 1 || q > 20)
            problems.add("quantity must be a whole number from 1 to 20");
        return problems;
    }

    public static void main(String[] args) {
        String prompt = "Turn this into JSON with keys item, quantity, notes: \"two pad thai please, no peanuts\"";
        for (int attempt = 1; attempt <= 3; attempt++) {
            String reply = fakeModel(prompt);
            System.out.println("attempt " + attempt + " reply: " + reply);
            Map<String, Object> order = Map.of();
            List<String> problems;
            try {
                order = extractJson(reply);
                problems = check(order);
            } catch (IllegalArgumentException e) {
                problems = List.of(e.getMessage());
            }
            if (problems.isEmpty()) {
                System.out.println("valid order: item=" + order.get("item") + ", quantity=" + order.get("quantity")
                        + ", notes=" + order.getOrDefault("notes", ""));
                return;
            }
            System.out.println("  rejected: " + String.join("; ", problems));
            prompt += "\nYour last answer was wrong: " + String.join("; ", problems) + ". Reply with the JSON only.";
        }
        System.out.println("gave up after 3 attempts: show the customer a form instead");
    }
}
