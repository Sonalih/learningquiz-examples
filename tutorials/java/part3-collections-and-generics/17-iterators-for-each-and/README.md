# Lesson 17: Iterators, for-each, and ConcurrentModificationException

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 2, Collections and Streams**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part3-collections-and-generics/17-iterators-for-each-and/ex1 && java Demo.java && cd -
cd tutorials/java/part3-collections-and-generics/17-iterators-for-each-and/ex1-try-remove-inside-a-for-each-loop && java Demo.java && cd -
cd tutorials/java/part3-collections-and-generics/17-iterators-for-each-and/ex1-try-remove-the-second-to-last-item-no && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
odd only: [1, 3, 5]
up to 4: [1, 2, 3, 4]
```

### `ex1-try-remove-inside-a-for-each-loop`: Remove inside a for-each loop (stops with an error on purpose)

```
odd only: [1, 3, 5]
Exception in thread "main" java.util.ConcurrentModificationException
	at Demo.main(Demo.java:13)
```

### `ex1-try-remove-the-second-to-last-item-no`: Remove the second-to-last item: no exception, wrong result

```
odd only: [1, 3, 5]
up to 4: [1, 2, 3, 4, 6]
```
