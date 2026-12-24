import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.Semaphore;
import java.util.concurrent.atomic.AtomicInteger;

public class Demo {
    static final int LIMIT = 100;
    static final Semaphore apiSlots = new Semaphore(LIMIT);
    static final AtomicInteger inside = new AtomicInteger();
    static final AtomicInteger peak = new AtomicInteger();

    static String callPartner(int id) throws InterruptedException {
        apiSlots.acquire();                              // a Semaphore caps a scarce resource
        try {
            peak.accumulateAndGet(inside.incrementAndGet(), Math::max);
            Thread.sleep(20);                            // blocking: the carrier thread is free meanwhile
            inside.decrementAndGet();
            return "reply " + id;
        } finally {
            apiSlots.release();
        }
    }

    public static void main(String[] args) throws Exception {
        List<Future<String>> replies = new ArrayList<>();
        try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {
            for (int i = 1; i <= 10000; i++) {
                int id = i;
                replies.add(executor.submit(() -> callPartner(id)));
            }
        }                                                // close() waits for every task
        System.out.println(replies.size() + " replies, last: " + replies.get(replies.size() - 1).get());
        System.out.println("never more than " + LIMIT + " at once: " + (peak.get() <= LIMIT));

        Thread t = Thread.ofVirtual().name("worker").start(() -> {});
        t.join();
        System.out.println("virtual? " + t.isVirtual() + ", daemon? " + t.isDaemon());
    }
}

// requires Java 21
