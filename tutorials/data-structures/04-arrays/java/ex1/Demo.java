import java.util.*;

class Demo {
    static int[] data = new int[2];
    static int size = 0;

    static void add(int value) {
        if (size == data.length) {                            // full: allocate a bigger array and copy
            int bigger = data.length + (data.length >> 1) + 1;
            data = Arrays.copyOf(data, bigger);
            System.out.println("grew to capacity " + bigger);
        }
        data[size++] = value;
    }

    public static void main(String[] args) {
        for (int i = 1; i <= 8; i++) add(i * 10);
        System.out.println(Arrays.toString(Arrays.copyOf(data, size)) + " size " + size);
        List<Integer> list = new ArrayList<>(List.of(10, 20, 30));
        list.add(0, 5);                                       // insert at the front shifts every element
        System.out.println(list + " index 2 = " + list.get(2));
    }
}
