# Lesson 19: Exception handling: try, catch, finally, and try-with-resources

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 1, Java Basics**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part4-exceptions/19-exception-handling-try-catch-finally-and-try/ex1 && java Demo.java && cd -
cd tutorials/java/part4-exceptions/19-exception-handling-try-catch-finally-and-try/ex1-try-close-fails-too-suppressed-exceptions && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
finally for 42
42
bad number: 4x2
finally for 4x2
-1
open A
open B
working
close B
close A
caught boom
```

### `ex1-try-close-fails-too-suppressed-exceptions`: close() fails too: suppressed exceptions

```
finally for 42
42
bad number: 4x2
finally for 4x2
-1
open A
open B
working
close B
close A
caught boom, suppressed 2
```
