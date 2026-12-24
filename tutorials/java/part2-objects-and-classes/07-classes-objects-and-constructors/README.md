# Lesson 7: Classes, objects, and constructors

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 1, Java Basics**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part2-objects-and-classes/07-classes-objects-and-constructors/ex1 && java Demo.java && cd -
cd tutorials/java/part2-objects-and-classes/07-classes-objects-and-constructors/ex1-try-same-data-different-objects && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
Moonlight (612 pages)
Poems (100 pages)
books created: 2
```

### `ex1-try-same-data-different-objects`: Same data, different objects

```
Moonlight (612 pages)
Poems (100 pages)
books created: 2
false
false
```
