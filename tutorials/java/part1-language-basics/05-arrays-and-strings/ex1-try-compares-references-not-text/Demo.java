import java.util.Arrays;

public class Demo {
    public static void main(String[] args) {
        int[] scores = {70, 85, 92};
        scores[1] = 88;
        System.out.println(Arrays.toString(scores) + " length " + scores.length);

        String a = "java";
        String b = a.toUpperCase();
        System.out.println(a + " " + b);

        StringBuilder sb = new StringBuilder();
        for (int s : scores) sb.append(s).append(';');
        System.out.println(sb);

        String x = new String("hi");
        System.out.println((x == "hi") + " " + x.equals("hi"));
    }
}

// requires Java 17
