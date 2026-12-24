# Lesson 42: Flexible constructor bodies

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 4, Java 8 to 25**.

## How to run

You need **Java 25 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part9-java-22-to-25/42-flexible-constructor-bodies/ex1 && java Demo.java && cd -
cd tutorials/java/part9-java-22-to-25/42-flexible-constructor-bodies/ex1-try-reject-a-bad-level && java Demo.java && cd -
cd tutorials/java/part9-java-22-to-25/42-flexible-constructor-bodies/ex1-try-assign-the-field-after-super && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
Person created for Ada
an employee of level 3
Person created for Bob
an employee of level 2
```

### `ex1-try-reject-a-bad-level`: Reject a bad level (stops with an error on purpose)

```
Person created for Ada
an employee of level 3
Exception in thread "main" java.lang.IllegalArgumentException: level must be at least 1
	at Demo$Employee.<init>(Demo.java:19)
	at Demo.main(Demo.java:32)
```

### `ex1-try-assign-the-field-after-super`: Assign the field after super(...)

```
Person created for Ada
an employee of level 0
Person created for Bob
an employee of level 0
```
