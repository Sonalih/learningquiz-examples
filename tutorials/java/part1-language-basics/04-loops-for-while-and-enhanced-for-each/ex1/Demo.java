import java.util.List;

public class Demo {
    public static void main(String[] args) {
        int sum = 0;
        for (int i = 1; i <= 5; i++) sum += i;
        System.out.println("sum 1..5 = " + sum);

        int n = 27, steps = 0;
        while (n != 1) {
            n = (n % 2 == 0) ? n / 2 : 3 * n + 1;
            steps++;
        }
        System.out.println("27 reaches 1 after " + steps + " steps");

        List<String> names = List.of("Ann", "Bo", "Cy", "Di");
        for (String name : names) {
            if (name.equals("Bo")) continue;
            if (name.equals("Di")) break;
            System.out.println("hello " + name);
        }
    }
}

// requires Java 17
