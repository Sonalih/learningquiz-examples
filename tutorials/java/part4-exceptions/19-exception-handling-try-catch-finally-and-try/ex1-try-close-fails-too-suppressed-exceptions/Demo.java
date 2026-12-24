public class Demo {
    static class Res implements AutoCloseable {
        final String name;
        Res(String name) {
            this.name = name;
            System.out.println("open " + name);
        }
        @Override public void close() { System.out.println("close " + name); throw new IllegalArgumentException("close failed " + name); }
    }

    static int parse(String text) {
        try {
            return Integer.parseInt(text);
        } catch (NumberFormatException e) {
            System.out.println("bad number: " + text);
            return -1;
        } finally {
            System.out.println("finally for " + text);
        }
    }

    public static void main(String[] args) {
        System.out.println(parse("42"));
        System.out.println(parse("4x2"));
        try (Res a = new Res("A"); Res b = new Res("B")) {
            System.out.println("working");
            throw new IllegalStateException("boom");
        } catch (IllegalStateException e) {
            System.out.println("caught " + e.getMessage() + ", suppressed " + e.getSuppressed().length);
        }
    }
}

// requires Java 17
