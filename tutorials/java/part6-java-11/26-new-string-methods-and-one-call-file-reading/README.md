# Lesson 26: New String methods and one-call file reading

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 4, Java 8 to 25**.

## How to run

You need **Java 11 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part6-java-11/26-new-string-methods-and-one-call-file-reading/ex1 && java Demo.java && cd -
cd tutorials/java/part6-java-11/26-new-string-methods-and-one-call-file-reading/ex1-try-a-negative-repeat-count && java Demo.java && cd -
cd tutorials/java/part6-java-11/26-new-string-methods-and-one-call-file-reading/ex1-try-write-a-longer-file && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
blank? true, empty? false
trim 7 characters, strip 3
------------
lines: 3, with text: 2
3 words, first is fix
```

### `ex1-try-a-negative-repeat-count`: A negative repeat count (stops with an error on purpose)

```
blank? true, empty? false
trim 7 characters, strip 3
Exception in thread "main" java.lang.IllegalArgumentException: count is negative: -1
	at Demo.main(Demo.java:13)
```

### `ex1-try-write-a-longer-file`: Write a longer file

```
blank? true, empty? false
trim 7 characters, strip 3
------------
lines: 6, with text: 3
3 words, first is fix
```
