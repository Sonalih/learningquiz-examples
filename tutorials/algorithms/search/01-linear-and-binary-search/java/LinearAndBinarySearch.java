// Linear search vs binary search: count the comparisons, not the seconds.
public class LinearAndBinarySearch {

    // returns {index, steps}
    static int[] linearSearch(int[] items, int target) {
        int steps = 0;
        for (int i = 0; i < items.length; i++) {
            steps++;
            if (items[i] == target) return new int[] {i, steps};
        }
        return new int[] {-1, steps};
    }

    static int[] binarySearch(int[] items, int target) {
        int lo = 0, hi = items.length - 1, steps = 0;
        while (lo <= hi) {
            steps++;
            int mid = (lo + hi) >>> 1;  // >>> avoids overflow for huge arrays
            if (items[mid] == target) return new int[] {mid, steps};
            if (items[mid] < target) lo = mid + 1; else hi = mid - 1;
        }
        return new int[] {-1, steps};
    }

    /** Lower bound: the first position whose value is >= target (where target would be inserted). */
    static int firstAtLeast(int[] items, int target) {
        int lo = 0, hi = items.length;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (items[mid] < target) lo = mid + 1; else hi = mid;
        }
        return lo;
    }

    public static void main(String[] args) {
        int[] prices = new int[20_000];  // 20,000 sorted prices: 5, 10, ..., 100000
        for (int i = 0; i < prices.length; i++) prices[i] = 5 * (i + 1);

        for (int target : new int[] {5, 50_000, 100_000, 7}) {
            int[] l = linearSearch(prices, target), b = binarySearch(prices, target);
            System.out.printf("find %6d: linear -> index %6d in %6d steps | binary -> index %6d in %2d steps%n",
                    target, l[0], l[1], b[0], b[1]);
        }
        int budget = 333, pos = firstAtLeast(prices, budget);
        System.out.printf("first price >= %d: %d at index %d%n", budget, prices[pos], pos);
        System.out.println("binary search needs sorted data; log2(20000) is about 14.3, so at most 15 steps");
    }
}
