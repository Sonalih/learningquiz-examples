# Lesson 6: Strings in depth: immutability, the pool and StringBuilder

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 1, Java Basics**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part1-language-basics/06-strings-in-depth-immutability-the-pool-and/ex1 && java Demo.java && cd -
cd tutorials/java/part1-language-basics/06-strings-in-depth-immutability-the-pool-and/ex1-try-strings-built-at-run-time-are-new && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
a == b: true, a == c: false, a.equals(c): true
c.intern() == a: true
012 012 true
[ada][grace][linus]
x|y|z 003.1
```

### `ex1-try-strings-built-at-run-time-are-new`: Strings built at run time are new objects

```
a == b: true, a == c: false, a.equals(c): true
c.intern() == a: true
true
false
012 012 true
[ada][grace][linus]
x|y|z 003.1
```
