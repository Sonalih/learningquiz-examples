# Lesson 13: Value classes: equals, hashCode, toString and immutability

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 1, Java Basics**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part2-objects-and-classes/13-value-classes-equals-hashcode-tostring-and/ex1 && java Demo.java && cd -
cd tutorials/java/part2-objects-and-classes/13-value-classes-equals-hashcode-tostring-and/ex1-try-remove-hashcode-from-money && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
set size 1 -> [5 EUR]
contains after the change: false, size 1
```

### `ex1-try-remove-hashcode-from-money`: Remove hashCode from Money

```
set size 2 -> [5 EUR, 5 EUR]
contains after the change: false, size 1
```
