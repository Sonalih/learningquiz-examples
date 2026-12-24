# Lesson 40: Previews, ZGC and handy small additions

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 4, Java 8 to 25**.

## How to run

You need **Java 21 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part8-java-21/40-previews-zgc-and-handy-small-additions/ex1 && java Demo.java && cd -
cd tutorials/java/part8-java-21/40-previews-zgc-and-handy-small-additions/ex1-try-search-a-narrower-range && java Demo.java && cd -
cd tutorials/java/part8-java-21/40-previews-zgc-and-handy-small-additions/ex1-try-min-bigger-than-max && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
clamp: 100 and 0
ababab----
indexOf('a', 2, 5): 3
[a, ,, b, ;, c]
emoji? true, is 'a' an emoji? false
```

### `ex1-try-search-a-narrower-range`: Search a narrower range

```
clamp: 100 and 0
ababab----
indexOf('a', 4, 5): -1
[a, ,, b, ;, c]
emoji? true, is 'a' an emoji? false
```

### `ex1-try-min-bigger-than-max`: min bigger than max (stops with an error on purpose)

```
Exception in thread "main" java.lang.IllegalArgumentException: 10 > 1
	at Demo.main(Demo.java:3)
```
