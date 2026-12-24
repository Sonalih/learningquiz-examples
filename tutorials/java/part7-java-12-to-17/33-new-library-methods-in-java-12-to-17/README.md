# Lesson 33: New library methods in Java 12 to 17

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 4, Java 8 to 25**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part7-java-12-to-17/33-new-library-methods-in-java-12-to-17/ex1 && java Demo.java && cd -
cd tutorials/java/part7-java-12-to-17/33-new-library-methods-in-java-12-to-17/ex1-try-tolist-is-read-only && java Demo.java && cd -
cd tutorials/java/part7-java-12-to-17/33-new-library-methods-in-java-12-to-17/ex1-try-a-helpful-nullpointerexception && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
Stats[count=4, avg=10.75]
[ANN, BOB], Hello, Duke!
[1, 10, 3, 30]
0aff
12K
```

### `ex1-try-tolist-is-read-only`: toList is read-only (stops with an error on purpose)

```
Stats[count=4, avg=10.75]
Exception in thread "main" java.lang.UnsupportedOperationException
	at Demo.main(Demo.java:19)
```

### `ex1-try-a-helpful-nullpointerexception`: A helpful NullPointerException

```
Stats[count=4, avg=10.75]
[ANN, BOB], Hello, Duke!
[1, 10, 3, 30]
Cannot invoke "String.length()" because "Demo.name" is null
0aff
12K
```
