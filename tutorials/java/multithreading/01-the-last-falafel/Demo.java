import java.util.concurrent.CountDownLatch;
import java.util.concurrent.atomic.AtomicInteger;

// Two customers try to buy the last falafel wrap at the same moment.
public class Demo {
    static int stock = 1;                                   // shared, unprotected
    static AtomicInteger safeStock = new AtomicInteger(1);  // shared, protected

    public static void main(String[] args) throws Exception {
        System.out.println("--- Unsafe: check, then buy ---");
        CountDownLatch bothChecked = new CountDownLatch(2);
        Runnable unsafeBuy = () -> {
            String who = Thread.currentThread().getName();
            if (stock > 0) {                                // both customers see 1 left...
                bothChecked.countDown();
                await(bothChecked);                         // ...before either one buys
                stock--;
                System.out.println(who + ": confirmed! stock is now " + stock);
            } else {
                System.out.println(who + ": sold out");
            }
        };
        runBoth(unsafeBuy);

        System.out.println("--- Safe: check and buy in one atomic step ---");
        Runnable safeBuy = () -> {
            String who = Thread.currentThread().getName();
            boolean bought = safeStock.getAndUpdate(n -> n > 0 ? n - 1 : n) > 0;
            System.out.println(who + (bought ? ": confirmed!" : ": sorry, sold out"));
        };
        runBoth(safeBuy);
        System.out.println("falafel left: " + safeStock.get());
    }

    static void runBoth(Runnable r) throws InterruptedException {
        Thread a = new Thread(r, "Customer 1"), b = new Thread(r, "Customer 2");
        a.start(); a.join(50);   // give customer 1 a head start so the output order is stable
        b.start(); a.join(); b.join();
    }

    static void await(CountDownLatch latch) {
        try { latch.await(); } catch (InterruptedException e) { Thread.currentThread().interrupt(); }
    }
}
