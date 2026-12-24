public class Demo {
    public static void main(String[] args) {
        int bill = 100, people = 3;
        System.out.println("each pays " + bill / people + ", remainder " + bill % people);
        System.out.println("each pays " + (double) bill / people);

        int stock = 5;
        stock += 2;
        stock++;
        System.out.println("stock " + stock);
        boolean ok = stock > 5 && stock < 10 || stock == 100;
        System.out.println("ok " + ok);
        int level = stock > 7 ? 2 : 1;
        System.out.println("level " + level);
        int zero = 0;
        System.out.println(10 / zero);
    }
}

// requires Java 17
// expect-error: this version stops with an error on purpose, so you can see the message.
