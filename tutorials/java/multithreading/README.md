# Multithreading: extra examples

New examples for the video **Session 3, Multithreading**. They go deeper than the Java tutorial's lessons 24 (threads, ExecutorService, CompletableFuture), 38 (virtual threads) and 44 (scoped values), which are in their own lesson folders. Each folder has one `Demo.java`: run it with `java Demo.java`.

| Folder | Example | What it shows |
|---|---|---|
| [01-the-last-falafel](01-the-last-falafel) | The last falafel | Two customers buy the last falafel at the same moment. |
| [02-race-condition](02-race-condition) | A race condition | Four threads add to one counter; `count++` is three steps (read, add, write), so updates get lost. |
| [03-three-fixes](03-three-fixes) | Three fixes | The same race fixed three ways: `synchronized`, `AtomicInteger` and `ReentrantLock`. |
| [04-deadlock](04-deadlock) | A deadlock | Two cooks each hold one pan and wait for the other's. |
| [05-concurrent-hashmap](05-concurrent-hashmap) | HashMap vs ConcurrentHashMap | Four tills count orders per city at the same time. |
| [06-parallel-calls](06-parallel-calls) | Parallel calls with CompletableFuture | Price, stock and delivery time each take about 300 ms. |
