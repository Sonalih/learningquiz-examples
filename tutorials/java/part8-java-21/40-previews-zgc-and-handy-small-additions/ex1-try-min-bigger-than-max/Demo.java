public class Demo {
    public static void main(String[] args) {
        System.out.println("clamp: " + Math.clamp(150, 0, 100) + " and " + Math.clamp(-5, 10, 1));

        var sb = new StringBuilder();
        sb.repeat("ab", 3);
        sb.repeat('-', 4);
        System.out.println(sb);

        System.out.println("indexOf('a', 2, 5): " + "banana".indexOf('a', 2, 5));
        System.out.println(java.util.Arrays.toString("a,b;c".splitWithDelimiters("[,;]", 0)));
        System.out.println("emoji? " + Character.isEmoji(0x1F600) + ", is 'a' an emoji? " + Character.isEmoji('a'));
    }
}

// requires Java 21
// expect-error: this version stops with an error on purpose, so you can see the message.
