import java.util.concurrent.CompletableFuture;

// The order page needs a price, the stock level and a delivery time.
// Each "service" takes about 300 ms. Ask them one by one, or all at once.
public class Demo {
    public static void main(String[] args) {
        long t0 = System.nanoTime();
        String one = price() + ", " + stock() + ", " + deliveryTime();
        System.out.printf("one by one: %s (about %.1f s)%n", one, seconds(t0));

        long t1 = System.nanoTime();
        CompletableFuture<String> p = CompletableFuture.supplyAsync(Demo::price);
        CompletableFuture<String> s = CompletableFuture.supplyAsync(Demo::stock);
        CompletableFuture<String> d = CompletableFuture.supplyAsync(Demo::deliveryTime);
        String all = p.thenCombine(s, (a, b) -> a + ", " + b).thenCombine(d, (ab, c) -> ab + ", " + c).join();
        System.out.printf("all at once: %s (about %.1f s)%n", all, seconds(t1));
    }

    static String price()        { slow(); return "6.50 GBP"; }
    static String stock()        { slow(); return "12 left"; }
    static String deliveryTime() { slow(); return "25 min"; }

    static void slow() {
        try { Thread.sleep(300); } catch (InterruptedException e) { Thread.currentThread().interrupt(); }
    }

    static double seconds(long start) {
        return Math.round((System.nanoTime() - start) / 1e8) / 10.0;
    }
}
