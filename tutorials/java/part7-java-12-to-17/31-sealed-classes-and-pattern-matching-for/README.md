# Lesson 31: Sealed classes and pattern matching for instanceof

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 4, Java 8 to 25**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part7-java-12-to-17/31-sealed-classes-and-pattern-matching-for/ex1 && java Demo.java && cd -
cd tutorials/java/part7-java-12-to-17/31-sealed-classes-and-pattern-matching-for/ex1-try-a-circle-that-is-too-small && java Demo.java && cd -
cd tutorials/java/part7-java-12-to-17/31-sealed-classes-and-pattern-matching-for/ex1-try-test-a-different-type && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
Circle[radius=1.0] has area 3.14
Square[side=2.0] has area 4.00
Rect[w=2.0, h=3.0] has area 6.00
a big enough circle: 1.0
```

### `ex1-try-a-circle-that-is-too-small`: A circle that is too small

```
Circle[radius=0.25] has area 0.20
Square[side=2.0] has area 4.00
Rect[w=2.0, h=3.0] has area 6.00
```

### `ex1-try-test-a-different-type`: Test a different type

```
Circle[radius=1.0] has area 3.14
Square[side=2.0] has area 4.00
Rect[w=2.0, h=3.0] has area 6.00
a long string: tea
```
