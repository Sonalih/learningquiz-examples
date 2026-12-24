# Lesson 4: Loops: for, while, and enhanced for-each

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 1, Java Basics**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part1-language-basics/04-loops-for-while-and-enhanced-for-each/ex1 && java Demo.java && cd -
cd tutorials/java/part1-language-basics/04-loops-for-while-and-enhanced-for-each/ex1-try-remove-continue-and-break && java Demo.java && cd -
cd tutorials/java/part1-language-basics/04-loops-for-while-and-enhanced-for-each/ex1-try-off-by-one-use-instead-of && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
sum 1..5 = 15
27 reaches 1 after 111 steps
hello Ann
hello Cy
```

### `ex1-try-remove-continue-and-break`: Remove continue and break

```
sum 1..5 = 15
27 reaches 1 after 111 steps
hello Ann
hello Bo
hello Cy
hello Di
```

### `ex1-try-off-by-one-use-instead-of`: Off by one: use < instead of <=

```
sum 1..5 = 10
27 reaches 1 after 111 steps
hello Ann
hello Cy
```
