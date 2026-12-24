# Lesson 45: Platform changes since Java 21

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 4, Java 8 to 25**.

## How to run

You need **Java 25 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part9-java-22-to-25/45-platform-changes-since-java-21/ex1 && java Demo.java && cd -
cd tutorials/java/part9-java-22-to-25/45-platform-changes-since-java-21/ex2 && java Demo.java && cd -
cd tutorials/java/part9-java-22-to-25/45-platform-changes-since-java-21/ex2-try-another-string && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
class Demo has 3 methods:
  <init>()V
  main([Ljava/lang/String;)V
  lambda$main$0(Ljava/lang/classfile/MethodModel;)V
```

### `ex2`: Original

```
C says the length is 14
```

### `ex2-try-another-string`: Another string

```
C says the length is 10
```
