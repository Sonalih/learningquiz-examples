// Finding a word in text: the naive way vs Knuth-Morris-Pratt (KMP).
// KMP never moves backwards in the text: it remembers how much of the pattern still matches.
import java.util.ArrayList;
import java.util.List;
import java.util.stream.Collectors;

public class KmpSearch {

    static long steps;

    static List<Integer> naiveSearch(String text, String pattern) {
        List<Integer> found = new ArrayList<>();
        steps = 0;
        for (int start = 0; start + pattern.length() <= text.length(); start++) {
            int j = 0;
            while (j < pattern.length()) {
                steps++;
                if (text.charAt(start + j) != pattern.charAt(j)) break;
                j++;
            }
            if (j == pattern.length()) found.add(start);
        }
        return found;
    }

    /** table[i] = length of the longest proper prefix of pattern[0..i] that is also its suffix. */
    static int[] prefixTable(String pattern) {
        int[] table = new int[pattern.length()];
        int k = 0;
        for (int i = 1; i < pattern.length(); i++) {
            while (k > 0 && pattern.charAt(i) != pattern.charAt(k)) k = table[k - 1];
            if (pattern.charAt(i) == pattern.charAt(k)) k++;
            table[i] = k;
        }
        return table;
    }

    static List<Integer> kmpSearch(String text, String pattern) {
        int[] table = prefixTable(pattern);
        List<Integer> found = new ArrayList<>();
        int k = 0;
        steps = 0;
        for (int i = 0; i < text.length(); i++) {
            char ch = text.charAt(i);
            while (k > 0 && ch != pattern.charAt(k)) {
                steps++;
                k = table[k - 1];
            }
            steps++;
            if (ch == pattern.charAt(k)) {
                k++;
                if (k == pattern.length()) {
                    found.add(i - k + 1);
                    k = table[k - 1];
                }
            }
        }
        return found;
    }

    public static void main(String[] args) {
        String text = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaab".repeat(20);  // 1,000 characters, a worst case
        String pattern = "aaaaaaaaab";
        StringBuilder t = new StringBuilder();
        for (int v : prefixTable(pattern)) t.append(t.length() == 0 ? "" : " ").append(v);
        System.out.println("prefix table of " + pattern + " -> " + t);
        List<Integer> n = naiveSearch(text, pattern);
        long naiveSteps = steps;
        List<Integer> k = kmpSearch(text, pattern);
        System.out.println("naive: " + n.size() + " matches, " + naiveSteps + " character comparisons");
        System.out.println("KMP:   " + k.size() + " matches, " + steps + " character comparisons");
        System.out.println("same matches: " + n.equals(k) + " | first three at "
                + k.subList(0, 3).stream().map(String::valueOf).collect(Collectors.joining(" ")));
    }
}
