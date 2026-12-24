# Lesson 18: Comparable vs Comparator

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 2, Collections and Streams**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part3-collections-and-generics/18-comparable-vs-comparator/ex1 && java Demo.java && cd -
cd tutorials/java/part3-collections-and-generics/18-comparable-vs-comparator/ex1-try-a-treeset-drops-items-that-compare-as && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
natural: [Ann(30), Bo(30), Cy(41)]
by name: [Ann(30), Bo(30), Cy(41)]
oldest first, then name: [Cy(41), Ann(30), Bo(30)]
```

### `ex1-try-a-treeset-drops-items-that-compare-as`: A TreeSet drops items that compare as equal

```
natural: [Ann(30), Bo(30), Cy(41)]
tree set size: 2
by name: [Ann(30), Bo(30), Cy(41)]
oldest first, then name: [Cy(41), Ann(30), Bo(30)]
```
