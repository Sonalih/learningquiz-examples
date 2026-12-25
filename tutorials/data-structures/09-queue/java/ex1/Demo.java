import java.util.*;

class Demo {
    public static void main(String[] args) {
        Queue<String> tickets = new ArrayDeque<>();
        tickets.offer("ticket-1");
        tickets.offer("ticket-2");
        tickets.offer("ticket-3");
        System.out.println("next up: " + tickets.peek());
        while (!tickets.isEmpty()) System.out.println("serving " + tickets.poll());

        Deque<Integer> window = new ArrayDeque<>();   // a deque works at both ends
        window.addLast(1); window.addLast(2); window.addFirst(0);
        System.out.println(window + " first=" + window.pollFirst() + " last=" + window.pollLast());
    }
}
