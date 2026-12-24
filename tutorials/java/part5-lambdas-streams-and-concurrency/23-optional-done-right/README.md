# Lesson 23: Optional done right

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 2, Collections and Streams**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part5-lambdas-streams-and-concurrency/23-optional-done-right/ex1 && java Demo.java && cd -
cd tutorials/java/part5-lambdas-streams-and-concurrency/23-optional-done-right/ex1-try-orelsethrow-on-an-empty-optional && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
ada@example.com
no email on file
true
(computing the default...)
orElse:      ada@example.com 
orElseGet:   ada@example.com
```

### `ex1-try-orelsethrow-on-an-empty-optional`: orElseThrow on an empty Optional (stops with an error on purpose)

```
ada@example.com
no email on file
true
(computing the default...)
orElse:      ada@example.com 
orElseGet:   ada@example.com 
Exception in thread "main" java.util.NoSuchElementException: No value present
	at Demo.main(Demo.java:21)
```
