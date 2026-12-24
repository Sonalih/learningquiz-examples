# Lesson 3: Control flow: if, and the classic switch

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 1, Java Basics**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part1-language-basics/03-control-flow-if-and-the-classic-switch/ex1 && java Demo.java && cd -
cd tutorials/java/part1-language-basics/03-control-flow-if-and-the-classic-switch/ex1-try-add-the-missing-break && java Demo.java && cd -
cd tutorials/java/part1-language-basics/03-control-flow-if-and-the-classic-switch/ex1-try-try-a-weekday && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
A B C F
weekend
low
mid
```

### `ex1-try-add-the-missing-break`: Add the missing break

```
A B C F
weekend
low
```

### `ex1-try-try-a-weekday`: Try a weekday

```
A B C F
weekday
low
mid
```
