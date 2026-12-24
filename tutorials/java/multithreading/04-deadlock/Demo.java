import java.lang.management.ManagementFactory;
import java.lang.management.ThreadInfo;
import java.lang.management.ThreadMXBean;

// Two cooks each hold one pan and wait for the other's: a deadlock.
public class Demo {
    static final Object fryingPan = new Object();
    static final Object saucepan = new Object();

    public static void main(String[] args) throws InterruptedException {
        Thread cook1 = new Thread(() -> cook(fryingPan, saucepan), "Cook 1");
        Thread cook2 = new Thread(() -> cook(saucepan, fryingPan), "Cook 2");   // opposite order: trouble
        cook1.setDaemon(true); cook2.setDaemon(true);
        cook1.start(); cook2.start();
        Thread.sleep(500);

        ThreadMXBean jvm = ManagementFactory.getThreadMXBean();
        long[] stuck = jvm.findDeadlockedThreads();
        if (stuck == null) {
            System.out.println("no deadlock this time");
        } else {
            System.out.println("Deadlock! " + stuck.length + " threads are waiting for each other:");
            for (ThreadInfo t : jvm.getThreadInfo(stuck)) {
                System.out.println("  " + t.getThreadName() + " waits for a pan held by " + t.getLockOwnerName());
            }
            System.out.println("Fix: every cook picks up the pans in the same order (frying pan first).");
        }
    }

    static void cook(Object first, Object second) {
        synchronized (first) {
            sleep(100);                       // long enough for the other cook to grab the other pan
            synchronized (second) {
                System.out.println(Thread.currentThread().getName() + " cooked a lunch");
            }
        }
    }

    static void sleep(long ms) {
        try { Thread.sleep(ms); } catch (InterruptedException e) { Thread.currentThread().interrupt(); }
    }
}
