# Lesson 8: Stack, heap and references: what a variable really holds

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 1, Java Basics**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part2-objects-and-classes/08-stack-heap-and-references-what-a-variable/ex1 && java Demo.java && cd -
cd tutorials/java/part2-objects-and-classes/08-stack-heap-and-references-what-a-variable/ex1-try-copy-the-point-instead-of-sharing-it && java Demo.java && cd -
cd tutorials/java/part2-objects-and-classes/08-stack-heap-and-references-what-a-variable/ex1-try-let-replace-return-the-new-point && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
a.x = 99
after the calls: a.x = 109, n = 5
```

### `ex1-try-copy-the-point-instead-of-sharing-it`: Copy the point instead of sharing it

```
a.x = 1
after the calls: a.x = 11, n = 5
```

### `ex1-try-let-replace-return-the-new-point`: Let replace return the new point

```
a.x = 99
after the calls: a.x = 0, n = 5
```
