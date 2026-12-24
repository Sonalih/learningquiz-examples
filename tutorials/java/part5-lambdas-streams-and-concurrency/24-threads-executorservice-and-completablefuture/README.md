# Lesson 24: Threads, ExecutorService and CompletableFuture

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 3, Multithreading**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part5-lambdas-streams-and-concurrency/24-threads-executorservice-and-completablefuture/ex1 && java Demo.java && cd -
cd tutorials/java/part5-lambdas-streams-and-concurrency/24-threads-executorservice-and-completablefuture/ex1-try-chain-another-step-with-thenapply && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
future: 49
total: 144
recovered: -1
counter: 2000
```

### `ex1-try-chain-another-step-with-thenapply`: Chain another step with thenApply

```
future: 49
total: 144
recovered: -1
counter: 2000
doubled price: 240
```
