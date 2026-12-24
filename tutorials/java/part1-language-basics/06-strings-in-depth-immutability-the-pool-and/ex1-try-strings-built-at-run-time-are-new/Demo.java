public class Demo {
    public static void main(String[] args) {
        String a = "tea";
        String b = "tea";
        String c = new String("tea");
        System.out.println("a == b: " + (a == b) + ", a == c: " + (a == c) + ", a.equals(c): " + a.equals(c));
        System.out.println("c.intern() == a: " + (c.intern() == a));
        System.out.println(("t" + "ea") == a);
        System.out.println(new StringBuilder("t").append("ea").toString() == a);

        String s = "";
        for (int i = 0; i < 3; i++) s += i;
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < 3; i++) sb.append(i);
        System.out.println(s + " " + sb + " " + s.equals(sb.toString()));

        String csv = " ada, grace ,linus ";
        for (String part : csv.split(",")) System.out.print("[" + part.strip() + "]");
        System.out.println();
        System.out.println(String.join("|", "x", "y", "z") + " " + String.format("%05.1f", 3.14159));
    }
}

// requires Java 17
