# Lesson 36: Pattern matching for switch

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 4, Java 8 to 25**.

## How to run

You need **Java 21 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part8-java-21/36-pattern-matching-for-switch/ex1 && java Demo.java && cd -
cd tutorials/java/part8-java-21/36-pattern-matching-for-switch/ex1-try-remove-case-null && java Demo.java && cd -
cd tutorials/java/part8-java-21/36-pattern-matching-for-switch/ex1-try-lower-the-guard-limit && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
Circle[radius=1.0] -> 3.14
Square[side=2.0] -> 4.00
Rect[w=2.0, h=3.0] -> 6.00
text of length 3
a blank string
the number 7
a big number
something else: Double
nothing at all
```

### `ex1-try-remove-case-null`: Remove case null (stops with an error on purpose)

```
Circle[radius=1.0] -> 3.14
Square[side=2.0] -> 4.00
Rect[w=2.0, h=3.0] -> 6.00
text of length 3
a blank string
the number 7
a big number
something else: Double
Exception in thread "main" java.lang.NullPointerException
	at Demo.label(Demo.java:18)
	at Demo.main(Demo.java:32)
```

### `ex1-try-lower-the-guard-limit`: Lower the guard limit

```
Circle[radius=1.0] -> 3.14
Square[side=2.0] -> 4.00
Rect[w=2.0, h=3.0] -> 6.00
text of length 3
a blank string
a big number
a big number
something else: Double
nothing at all
```
