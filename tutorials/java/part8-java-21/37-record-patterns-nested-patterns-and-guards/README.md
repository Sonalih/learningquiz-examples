# Lesson 37: Record patterns, nested patterns and guards

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 4, Java 8 to 25**.

## How to run

You need **Java 21 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part8-java-21/37-record-patterns-nested-patterns-and-guards/ex1 && java Demo.java && cd -
cd tutorials/java/part8-java-21/37-record-patterns-nested-patterns-and-guards/ex1-try-tilt-the-first-line && java Demo.java && cd -
cd tutorials/java/part8-java-21/37-record-patterns-nested-patterns-and-guards/ex1-try-lower-the-huge-circle-limit && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
vertical line at x=1
line from Point[x=0, y=0] to Point[x=3, y=4]
huge circle
circle of radius 2.0
a box holding the text hi
a box holding 42
something else
nothing
above the diagonal: 2,9
```

### `ex1-try-tilt-the-first-line`: Tilt the first line

```
line from Point[x=1, y=1] to Point[x=2, y=5]
line from Point[x=0, y=0] to Point[x=3, y=4]
huge circle
circle of radius 2.0
a box holding the text hi
a box holding 42
something else
nothing
above the diagonal: 2,9
```

### `ex1-try-lower-the-huge-circle-limit`: Lower the huge-circle limit

```
vertical line at x=1
line from Point[x=0, y=0] to Point[x=3, y=4]
huge circle
huge circle
a box holding the text hi
a box holding 42
something else
nothing
above the diagonal: 2,9
```
