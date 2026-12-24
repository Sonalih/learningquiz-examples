# Lesson 38: Virtual threads: thread-per-request at scale

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 3, Multithreading**.

## How to run

You need **Java 21 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part8-java-21/38-virtual-threads-thread-per-request-at-scale/ex1 && java Demo.java && cd -
cd tutorials/java/part8-java-21/38-virtual-threads-thread-per-request-at-scale/ex1-try-ten-thousand-virtual-threads && java Demo.java && cd -
cd tutorials/java/part8-java-21/38-virtual-threads-thread-per-request-at-scale/ex1-try-only-10-at-a-time && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
1000 replies, last: reply 1000
never more than 100 at once: true
virtual? true, daemon? true
```

### `ex1-try-ten-thousand-virtual-threads`: Ten thousand virtual threads

```
10000 replies, last: reply 10000
never more than 100 at once: true
virtual? true, daemon? true
```

### `ex1-try-only-10-at-a-time`: Only 10 at a time

```
1000 replies, last: reply 1000
never more than 10 at once: true
virtual? true, daemon? true
```
