import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;

public class Demo {
    public static void main(String[] args) throws Exception {
        ExecutorService pool = Executors.newFixedThreadPool(4);
        try {
            Future<Integer> square = pool.submit(() -> 7 * 7);
            System.out.println("future: " + square.get());

            CompletableFuture<Integer> price = CompletableFuture.supplyAsync(() -> 120, pool);
            CompletableFuture<Integer> tax = CompletableFuture.supplyAsync(() -> 24, pool);
            System.out.println("total: " + price.thenCombine(tax, Integer::sum).join());

            CompletableFuture<Integer> failing = CompletableFuture.supplyAsync(() -> {
                if (true) throw new IllegalStateException("service down");
                return 1;
            }, pool);
            System.out.println("recovered: " + failing.exceptionally(ex -> -1).join());

            AtomicInteger counter = new AtomicInteger();
            List<Callable<Void>> jobs = new ArrayList<>();
            for (int t = 0; t < 2; t++) {
                jobs.add(() -> {
                    for (int i = 0; i < 1000; i++) counter.incrementAndGet();
                    return null;
                });
            }
            pool.invokeAll(jobs);
            System.out.println("counter: " + counter.get());
            System.out.println("doubled price: " + price.thenApply(p -> p * 2).join());
        } finally {
            pool.shutdown();
        }
    }
}

// requires Java 17
