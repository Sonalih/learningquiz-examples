# Lesson 39: Sequenced collections: first, last and reversed

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 2, Collections and Streams**.

## How to run

You need **Java 21 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part8-java-21/39-sequenced-collections-first-last-and-reversed/ex1 && java Demo.java && cd -
cd tutorials/java/part8-java-21/39-sequenced-collections-first-last-and-reversed/ex1-try-a-treeset-cannot-addfirst && java Demo.java && cd -
cd tutorials/java/part8-java-21/39-sequenced-collections-first-last-and-reversed/ex1-try-the-first-of-an-empty-list && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
[a, b, c, d], first a, last d
reversed view: [e, d, c, b, a]
[z, x, y]
{al=1, bo=2}, last entry bo=2
```

### `ex1-try-a-treeset-cannot-addfirst`: A TreeSet cannot addFirst (stops with an error on purpose)

```
[a, b, c, d], first a, last d
reversed view: [e, d, c, b, a]
Exception in thread "main" java.lang.UnsupportedOperationException
	at Demo.main(Demo.java:15)
```

### `ex1-try-the-first-of-an-empty-list`: The first of an empty list (stops with an error on purpose)

```
[a, b, c, d], first a, last d
reversed view: [e, d, c, b, a]
[z, x, y]
Exception in thread "main" java.util.NoSuchElementException
	at Demo.main(Demo.java:17)
```
