# Lesson 34: Strong encapsulation and removed features in Java 17

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 4, Java 8 to 25**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part7-java-12-to-17/34-strong-encapsulation-and-removed-features-in/ex1 && java Demo.java && cd -
cd tutorials/java/part7-java-12-to-17/34-strong-encapsulation-and-removed-features-in/ex1-try-open-a-public-field && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
InaccessibleObjectException: Unable to make field private final byte[] java.lang.String.value accessible: module java.base does not "opens java.lang"
own field: 7
```

### `ex1-try-open-a-public-field`: Open a public field

```
setAccessible worked
own field: 7
```
