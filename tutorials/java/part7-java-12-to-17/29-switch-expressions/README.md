# Lesson 29: Switch expressions

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 4, Java 8 to 25**.

## How to run

You need **Java 14 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part7-java-12-to-17/29-switch-expressions/ex1 && java Demo.java && cd -
cd tutorials/java/part7-java-12-to-17/29-switch-expressions/ex1-try-the-old-form-falls-through && java Demo.java && cd -
cd tutorials/java/part7-java-12-to-17/29-switch-expressions/ex1-try-more-stars-for-high && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
Weekend, Weekday, Not a day
LOW -> 1
MEDIUM -> 2
HIGH -> 3
no arguments
```

### `ex1-try-the-old-form-falls-through`: The old form falls through

```
Weekend Monday-ish, Other, Other
LOW -> 1
MEDIUM -> 2
HIGH -> 3
no arguments
```

### `ex1-try-more-stars-for-high`: More stars for HIGH

```
Weekend, Weekday, Not a day
LOW -> 1
MEDIUM -> 2
HIGH -> 7
no arguments
```
