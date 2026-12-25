import java.util.*;

class Demo {
    static int index(String key, int capacity) {
        int h = key.hashCode();                 // Java's String hash
        h ^= (h >>> 16);                        // spread the high bits into the low bits (HashMap does this)
        return (capacity - 1) & h;              // pick a bucket: capacity is a power of two
    }

    public static void main(String[] args) {
        List<List<String>> buckets = new ArrayList<>();
        for (int i = 0; i < 8; i++) buckets.add(new ArrayList<>());
        for (String key : new String[]{"cat", "dog", "owl", "Aa", "BB"})
            buckets.get(index(key, 8)).add(key);          // chaining: colliding keys share a bucket
        for (int i = 0; i < 8; i++) if (!buckets.get(i).isEmpty()) System.out.println("bucket " + i + ": " + buckets.get(i));
        System.out.println("hash(Aa)=" + "Aa".hashCode() + " hash(BB)=" + "BB".hashCode());
    }
}
