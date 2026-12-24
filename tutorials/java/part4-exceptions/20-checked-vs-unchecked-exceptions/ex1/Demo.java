import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;

public class Demo {
    static class OutOfStockException extends Exception {
        OutOfStockException(String item) { super(item + " is out of stock"); }
    }

    static void buy(String item, int stock) throws OutOfStockException {
        if (stock == 0) throw new OutOfStockException(item);
        System.out.println("bought " + item);
    }

    static int ratio(int a, int b) { return a / b; }

    public static void main(String[] args) {
        try {
            buy("tea", 3);
            buy("jam", 0);
        } catch (OutOfStockException e) {
            System.out.println("checked: " + e.getMessage());
        }
        try {
            ratio(1, 0);
        } catch (ArithmeticException e) {
            System.out.println("unchecked: " + e.getMessage());
        }
        try {
            Files.readString(Path.of("no-such-file.txt"));
        } catch (IOException e) {
            System.out.println("io: " + e.getClass().getSimpleName());
        }
        try {
            throw new RuntimeException("wrapped", new IOException("disk"));
        } catch (RuntimeException e) {
            System.out.println(e.getMessage() + ", caused by " + e.getCause().getMessage());
        }
    }
}

// requires Java 17
