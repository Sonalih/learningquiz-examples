# Lesson 30: Records: concise, immutable data carriers

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 4, Java 8 to 25**.

## How to run

You need **Java 16 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part7-java-12-to-17/30-records-concise-immutable-data-carriers/ex1 && java Demo.java && cd -
cd tutorials/java/part7-java-12-to-17/30-records-concise-immutable-data-carriers/ex1-try-break-the-validation-rule && java Demo.java && cd -
cd tutorials/java/part7-java-12-to-17/30-records-concise-immutable-data-carriers/ex1-try-a-record-cannot-change-so-build-a-copy && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
Point[x=3, y=4], x is 3
equals: true, same object: false
distance from the origin: 5.0
set contains b? true
range length: 7
```

### `ex1-try-break-the-validation-rule`: Break the validation rule (stops with an error on purpose)

```
Point[x=3, y=4], x is 3
equals: true, same object: false
distance from the origin: 5.0
set contains b? true
Exception in thread "main" java.lang.IllegalArgumentException: low 9 > high 2
	at Demo$Range.<init>(Demo.java:14)
	at Demo.main(Demo.java:28)
```

### `ex1-try-a-record-cannot-change-so-build-a-copy`: A record cannot change, so build a copy

```
Point[x=3, y=4], x is 3
equals: true, same object: false
distance from the origin: 5.0
set contains b? true
Point[x=4, y=4] is a new record, a is still Point[x=3, y=4]
```
