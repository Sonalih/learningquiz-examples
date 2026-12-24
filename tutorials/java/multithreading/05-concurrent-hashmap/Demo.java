import java.util.HashMap;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.TimeUnit;

// Four tills count orders per city at the same time.
public class Demo {
    public static void main(String[] args) throws InterruptedException {
        System.out.println("HashMap:           " + countWith(new HashMap<>()));
        System.out.println("ConcurrentHashMap: " + countWith(new ConcurrentHashMap<>()));
        System.out.println("Each city should have 50000.");
    }

    static Map<String, Integer> countWith(Map<String, Integer> counts) throws InterruptedException {
        String[] cities = {"Shoreditch", "Camden", "Soho"};
        ExecutorService tills = Executors.newFixedThreadPool(4);
        for (int till = 0; till < 4; till++) {
            tills.submit(() -> {
                for (int i = 0; i < 37_500; i++) {
                    counts.merge(cities[i % 3], 1, Integer::sum);   // safe only on a concurrent map
                }
            });
        }
        tills.shutdown();
        tills.awaitTermination(30, TimeUnit.SECONDS);
        return new java.util.TreeMap<>(counts);
    }
}
