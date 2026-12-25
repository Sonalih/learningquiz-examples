import java.util.*;

class Demo {
    public static void main(String[] args) {
        PriorityQueue<Integer> minHeap = new PriorityQueue<>();      // smallest element first
        for (int x : new int[]{42, 7, 19, 3, 25}) minHeap.add(x);
        System.out.print("in priority order:");
        while (!minHeap.isEmpty()) System.out.print(" " + minHeap.poll());
        System.out.println();

        int[] scores = {55, 91, 12, 78, 66, 99, 31, 84};
        PriorityQueue<Integer> top3 = new PriorityQueue<>();         // keeps the 3 largest seen so far
        for (int s : scores) {
            top3.add(s);
            if (top3.size() > 3) top3.poll();                        // drop the smallest of the four
        }
        List<Integer> best = new ArrayList<>(top3);
        Collections.sort(best, Collections.reverseOrder());
        System.out.println("top 3 scores: " + best);
    }
}
