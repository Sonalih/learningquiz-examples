# Lesson 5: Arrays and Strings

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 1, Java Basics**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part1-language-basics/05-arrays-and-strings/ex1 && java Demo.java && cd -
cd tutorials/java/part1-language-basics/05-arrays-and-strings/ex1-try-compares-references-not-text && java Demo.java && cd -
cd tutorials/java/part1-language-basics/05-arrays-and-strings/ex1-try-read-past-the-end-of-the-array && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
[70, 88, 92] length 3
java JAVA
70;88;92;
true
```

### `ex1-try-compares-references-not-text`: == compares references, not text

```
[70, 88, 92] length 3
java JAVA
70;88;92;
false true
```

### `ex1-try-read-past-the-end-of-the-array`: Read past the end of the array (stops with an error on purpose)

```
[70, 88, 92] length 3
java JAVA
70;88;92;
Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: Index 3 out of bounds for length 3
	at Demo.main(Demo.java:18)
```
