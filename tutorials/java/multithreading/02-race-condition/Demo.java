// Four threads each add 1,000,000 to the same counter. The answer should be 4,000,000.
public class Demo {
    static int count = 0;

    public static void main(String[] args) throws InterruptedException {
        Runnable addMany = () -> {
            for (int i = 0; i < 1_000_000; i++) {
                count++;            // read, add one, write back: three steps that can interleave
            }
        };
        Thread[] tills = new Thread[4];
        for (int i = 0; i < tills.length; i++) {
            tills[i] = new Thread(addMany);
            tills[i].start();
        }
        for (Thread t : tills) t.join();
        System.out.println("expected 4000000, got " + count);
        System.out.println(count == 4_000_000 ? "lucky this time: run it again" : "lost " + (4_000_000 - count) + " updates (the number changes every run)");
    }
}
