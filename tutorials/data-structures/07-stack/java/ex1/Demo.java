import java.util.*;

class Demo {
    static boolean balanced(String text) {
        Deque<Character> stack = new ArrayDeque<>();
        for (char c : text.toCharArray()) {
            if ("([{".indexOf(c) >= 0) stack.push(c);               // remember every opener
            else if (")]}".indexOf(c) >= 0) {
                if (stack.isEmpty()) return false;                   // closer with no opener
                char open = stack.pop();                             // the most recent opener must match
                if ("([{".indexOf(open) != ")]}".indexOf(c)) return false;
            }
        }
        return stack.isEmpty();                                      // nothing left open
    }

    public static void main(String[] args) {
        for (String s : new String[]{"({[]})", "(]", "((", "a[b]{c}"})
            System.out.println(s + " -> " + balanced(s));
    }
}
