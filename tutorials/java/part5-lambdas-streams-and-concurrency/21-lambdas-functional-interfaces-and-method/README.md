# Lesson 21: Lambdas, functional interfaces and method references

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 2, Collections and Streams**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part5-lambdas-streams-and-concurrency/21-lambdas-functional-interfaces-and-method/ex1 && java Demo.java && cd -
cd tutorials/java/part5-lambdas-streams-and-concurrency/21-lambdas-functional-interfaces-and-method/ex1-try-sort-with-a-comparator-built-from-a && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
Ana
Raj
6 []
5
15
```

### `ex1-try-sort-with-a-comparator-built-from-a`: Sort with a comparator built from a method reference

```
Ana
Raj
6 []
5
15
[fig, kiwi, banana]
```
