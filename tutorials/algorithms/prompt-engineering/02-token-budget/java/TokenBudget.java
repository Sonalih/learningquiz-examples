// Fitting a chat into the model's context window: keep the system prompt,
// then the newest messages that still fit the token budget.
// Tokens are estimated as 1 per 4 characters (a common rule of thumb for English;
// real code asks the model's own tokenizer).
import java.util.LinkedList;
import java.util.List;

public class TokenBudget {

    record Message(String role, String text) {}

    static final int BUDGET = 60;
    static final String SYSTEM = "You are Nibbo, TiffinTrack's helper. Be short and polite.";
    static final List<Message> CHAT = List.of(
            new Message("user", "Hi! I ordered paneer tikka and dal makhani for my office team at noon."),
            new Message("assistant", "Thanks! Your order 4417 is confirmed for 12:00."),
            new Message("user", "Can you add two more rotis?"),
            new Message("assistant", "Done. Two rotis added to order 4417."),
            new Message("user", "Where is my rider now?"));

    static int tokens(String text) {
        return (text.length() + 3) / 4;  // rounds up
    }

    public static void main(String[] args) {
        int used = tokens(SYSTEM);
        LinkedList<Message> kept = new LinkedList<>();
        for (int i = CHAT.size() - 1; i >= 0; i--) {  // newest first
            int cost = tokens(CHAT.get(i).text());
            if (used + cost > BUDGET) break;
            kept.addFirst(CHAT.get(i));
            used += cost;
        }
        System.out.println("system prompt: " + tokens(SYSTEM) + " tokens, budget " + BUDGET);
        for (Message m : CHAT) {
            System.out.printf("  %s  %2d tokens  %-9s %s%n", kept.contains(m) ? "keep" : "drop", tokens(m.text()), m.role(), m.text());
        }
        System.out.println("sent: " + used + " tokens, " + kept.size() + " of " + CHAT.size() + " messages");
        System.out.println("The oldest message is dropped first. Real apps often replace it with a short summary instead.");
    }
}
