import java.util.concurrent.atomic.AtomicInteger;
import java.util.concurrent.locks.ReentrantLock;

// Three ways to fix the race condition from 02-race-condition.
public class Demo {
    static int syncCount = 0;
    static final Object key = new Object();
    static AtomicInteger atomicCount = new AtomicInteger();
    static int lockCount = 0;
    static final ReentrantLock lock = new ReentrantLock();

    public static void main(String[] args) throws InterruptedException {
        run(() -> { synchronized (key) { syncCount++; } });     // 1. one key to the stock room
        System.out.println("synchronized:  " + syncCount);

        run(atomicCount::incrementAndGet);                       // 2. one indivisible step
        System.out.println("AtomicInteger: " + atomicCount.get());

        run(() -> {                                              // 3. an explicit lock
            lock.lock();
            try { lockCount++; } finally { lock.unlock(); }
        });
        System.out.println("ReentrantLock: " + lockCount);
    }

    static void run(Runnable oneStep) throws InterruptedException {
        Runnable many = () -> { for (int i = 0; i < 100_000; i++) oneStep.run(); };
        Thread a = new Thread(many), b = new Thread(many);
        a.start(); b.start(); a.join(); b.join();
    }
}
