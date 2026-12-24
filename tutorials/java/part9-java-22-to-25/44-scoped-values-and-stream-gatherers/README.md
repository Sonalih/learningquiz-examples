# Lesson 44: Scoped values and stream gatherers

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 3, Multithreading**.

## How to run

You need **Java 25 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part9-java-22-to-25/44-scoped-values-and-stream-gatherers/ex1 && java Demo.java && cd -
cd tutorials/java/part9-java-22-to-25/44-scoped-values-and-stream-gatherers/ex1-try-read-it-with-nothing-bound && java Demo.java && cd -
cd tutorials/java/part9-java-22-to-25/44-scoped-values-and-stream-gatherers/ex1-try-map-in-parallel-keep-the-order && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
ada did opened order-1
admin did rebound for a moment
ada did closed order-1
bound outside? false
[[1, 2], [3, 4], [5]]
[[1, 2, 3], [2, 3, 4], [3, 4, 5]]
[1, 3, 6, 10]
```

### `ex1-try-read-it-with-nothing-bound`: Read it with nothing bound (stops with an error on purpose)

```
ada did opened order-1
admin did rebound for a moment
ada did closed order-1
bound outside? false
Exception in thread "main" java.util.NoSuchElementException: ScopedValue not bound
	at Demo.audit(Demo.java:8)
	at Demo.main(Demo.java:20)
```

### `ex1-try-map-in-parallel-keep-the-order`: Map in parallel, keep the order

```
ada did opened order-1
admin did rebound for a moment
ada did closed order-1
bound outside? false
[[1, 2], [3, 4], [5]]
[1, 4, 9, 16, 25]
[1, 3, 6, 10]
```
