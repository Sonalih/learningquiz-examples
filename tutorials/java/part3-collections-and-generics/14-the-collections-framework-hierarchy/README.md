# Lesson 14: The Collections Framework hierarchy

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 2, Collections and Streams**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part3-collections-and-generics/14-the-collections-framework-hierarchy/ex1 && java Demo.java && cd -
cd tutorials/java/part3-collections-and-generics/14-the-collections-framework-hierarchy/ex1-try-keep-insertion-order-with-linkedhashset && java Demo.java && cd -
cd tutorials/java/part3-collections-and-generics/14-the-collections-framework-hierarchy/ex1-try-list-of-returns-an-immutable-list && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
list  [red, green, red, blue]
set   [blue, green, red]
map   {blue=1, green=1, red=2}
stack pop: blue, queue poll: red
```

### `ex1-try-keep-insertion-order-with-linkedhashset`: Keep insertion order with LinkedHashSet

```
list  [red, green, red, blue]
set   [red, green, blue]
map   {blue=1, green=1, red=2}
stack pop: blue, queue poll: red
```

### `ex1-try-list-of-returns-an-immutable-list`: List.of returns an immutable list (stops with an error on purpose)

```
list  [red, green, red, blue]
Exception in thread "main" java.lang.UnsupportedOperationException
	at Demo.main(Demo.java:17)
```
