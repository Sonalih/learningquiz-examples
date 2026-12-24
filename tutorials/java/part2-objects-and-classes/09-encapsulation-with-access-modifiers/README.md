# Lesson 9: Encapsulation with access modifiers

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 1, Java Basics**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part2-objects-and-classes/09-encapsulation-with-access-modifiers/ex1 && java Demo.java && cd -
cd tutorials/java/part2-objects-and-classes/09-encapsulation-with-access-modifiers/ex1-try-make-the-field-visible-and-break-the && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
withdraw 30: true, balance 70.0
withdraw 500: false, balance 70.0
rejected: deposit must be positive
```

### `ex1-try-make-the-field-visible-and-break-the`: Make the field visible and break the rule

```
withdraw 30: false, balance -1000.0
withdraw 500: false, balance -1000.0
rejected: deposit must be positive
```
