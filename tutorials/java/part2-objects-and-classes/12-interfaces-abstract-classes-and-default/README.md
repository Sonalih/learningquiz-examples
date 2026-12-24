# Lesson 12: Interfaces, abstract classes, and default methods

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 1, Java Basics**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part2-objects-and-classes/12-interfaces-abstract-classes-and-default/ex1 && java Demo.java && cd -
cd tutorials/java/part2-objects-and-classes/12-interfaces-abstract-classes-and-default/ex1-try-remove-the-override-so-rect-uses-the && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
Circle with area 3.14
Rectangle 2.0x3.0, area 6.0
```

### `ex1-try-remove-the-override-so-rect-uses-the`: Remove the override so Rect uses the default

```
Circle with area 3.14
Rect with area 6.00
```
