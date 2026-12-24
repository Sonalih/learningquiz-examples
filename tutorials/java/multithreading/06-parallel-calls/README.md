# Parallel calls with CompletableFuture

Price, stock and delivery time each take about 300 ms. Asked one by one they take 0.9 s; with `CompletableFuture` they take 0.3 s.

A new example for the video **Session 3, Multithreading** (not from the tutorial). You need Java 21 or newer.

## How to run

From the top folder of the repo:

```bash
cd tutorials/java/multithreading/06-parallel-calls
java Demo.java
```

## What you should see

```
one by one: 6.50 GBP, 12 left, 25 min (about 0.9 s)
all at once: 6.50 GBP, 12 left, 25 min (about 0.3 s)
```

Note: The times depend on your computer.
