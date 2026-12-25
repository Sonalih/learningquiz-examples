import java.util.*;
import java.util.concurrent.*;

class Demo {
    static class Ring {                                         // circular queue: fixed size, the indexes wrap around
        final int[] a;
        int head, size;
        Ring(int capacity) { a = new int[capacity]; }
        boolean offer(int x) {
            if (size == a.length) return false;                 // full: refuse instead of growing
            a[(head + size) % a.length] = x;
            size++;
            return true;
        }
        int poll() {
            int x = a[head];
            head = (head + 1) % a.length;                       // wrap around to the start of the array
            size--;
            return x;
        }
    }

    public static void main(String[] args) throws Exception {
        Ring ring = new Ring(3);
        boolean a = ring.offer(1), b = ring.offer(2), c = ring.offer(3), d = ring.offer(4);
        System.out.println("ring offers 1..4: " + a + " " + b + " " + c + " " + d);       // the 4th is refused
        int first = ring.poll();
        boolean five = ring.offer(5);                           // reuses the freed slot at the start of the array
        System.out.println("poll " + first + ", offer 5: " + five + ", then " + ring.poll() + " " + ring.poll() + " " + ring.poll());

        Deque<String> deque = new ArrayDeque<>();               // double-ended: add and remove at both ends
        deque.addFirst("b"); deque.addFirst("a"); deque.addLast("c");
        System.out.println("deque " + deque + ", pollLast " + deque.pollLast() + ", pollFirst " + deque.pollFirst());

        PriorityQueue<String> tasks = new PriorityQueue<>(Comparator.comparingInt(String::length));   // shortest name first
        tasks.addAll(List.of("backup-job", "fix", "deploy"));
        StringBuilder order = new StringBuilder();
        while (!tasks.isEmpty()) order.append(tasks.poll()).append(' ');
        System.out.println("priority order: " + order.toString().trim());

        BlockingQueue<Integer> jobs = new ArrayBlockingQueue<>(2);       // producer blocks when full, consumer when empty
        Thread producer = new Thread(() -> {
            try { for (int i = 1; i <= 5; i++) jobs.put(i); jobs.put(-1); } catch (InterruptedException e) { }
        });
        producer.start();
        int sum = 0;
        for (int x = jobs.take(); x != -1; x = jobs.take()) sum += x;
        producer.join();
        System.out.println("consumer total: " + sum);
    }
}
