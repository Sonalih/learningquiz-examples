// "Did you mean...?": typo-tolerant search with edit distance (Levenshtein).
// The distance is the fewest single-letter inserts, deletes or changes that turn one word into another.
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class FuzzySearch {

    static final List<String> MENU = List.of("paneer tikka", "dal makhani", "veg biryani",
            "chole bhature", "masala dosa", "pav bhaji");

    static int editDistance(String a, String b) {
        int[] previous = new int[b.length() + 1];  // dynamic programming, one row at a time
        for (int j = 0; j <= b.length(); j++) previous[j] = j;
        for (int i = 1; i <= a.length(); i++) {
            int[] current = new int[b.length() + 1];
            current[0] = i;
            for (int j = 1; j <= b.length(); j++) {
                int change = a.charAt(i - 1) == b.charAt(j - 1) ? 0 : 1;
                current[j] = Math.min(Math.min(previous[j] + 1,   // delete
                                               current[j - 1] + 1), // insert
                                      previous[j - 1] + change);    // change (free if same letter)
            }
            previous = current;
        }
        return previous[b.length()];
    }

    /** Compare with the whole name and with each word in it, so "biriyani" finds "veg biryani".
     *  Allow about one typo per 3 letters: "pizza" is 3 changes from "tikka", far too many for 5 letters. */
    static String didYouMean(String query, List<String> dishes) {
        String best = null;
        int bestDistance = Integer.MAX_VALUE;
        for (String dish : dishes) {
            List<String> parts = new ArrayList<>(List.of(dish));
            parts.addAll(Arrays.asList(dish.split(" ")));
            for (String part : parts) {
                int d = editDistance(query, part);
                if (d <= Math.max(1, part.length() / 3) && d < bestDistance) {
                    best = dish;
                    bestDistance = d;
                }
            }
        }
        return best;
    }

    public static void main(String[] args) {
        System.out.println("edit distance kitten -> sitting: " + editDistance("kitten", "sitting"));
        for (String typed : List.of("paner tika", "dal makani", "biriyani", "masla dosa", "pizza")) {
            String guess = didYouMean(typed, MENU);
            System.out.printf("%-12s -> %s%n", typed, guess != null ? "did you mean " + guess : "no close match");
        }
    }
}
