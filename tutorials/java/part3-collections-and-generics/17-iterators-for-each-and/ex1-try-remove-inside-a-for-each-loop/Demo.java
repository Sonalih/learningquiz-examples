import java.util.*;

public class Demo {
    public static void main(String[] args) {
        List<Integer> nums = new ArrayList<>(List.of(1, 2, 3, 4, 5, 6));
        Iterator<Integer> it = nums.iterator();
        while (it.hasNext()) {
            if (it.next() % 2 == 0) it.remove();
        }
        System.out.println("odd only: " + nums);

        List<Integer> more = new ArrayList<>(List.of(1, 2, 3, 4, 5, 6));
        for (Integer n : more) {
            if (n == 2) more.remove(n);
        }
        System.out.println("up to 4: " + more);
    }
}

// requires Java 17
// expect-error: this version stops with an error on purpose, so you can see the message.
