# Lesson 1: Variables, primitive types, and var

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 1, Java Basics**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part1-language-basics/01-variables-primitive-types-and-var/ex1 && java Demo.java && cd -
cd tutorials/java/part1-language-basics/01-variables-primitive-types-and-var/ex1-try-use-long-so-it-cannot-overflow && java Demo.java && cd -
cd tutorials/java/part1-language-basics/01-variables-primitive-types-and-var/ex1-try-make-overflow-an-error && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
Ada owes 59.97, paid: false
biggest int + 1 = -2147483648
0.1 + 0.2 = 0.30000000000000004
```

### `ex1-try-use-long-so-it-cannot-overflow`: Use long so it cannot overflow

```
Ada owes 59.97, paid: false
biggest int + 1 = 2147483648
0.1 + 0.2 = 0.30000000000000004
```

### `ex1-try-make-overflow-an-error`: Make overflow an error (stops with an error on purpose)

```
Ada owes 59.97, paid: false
Exception in thread "main" java.lang.ArithmeticException: integer overflow
	at Demo.main(Demo.java:11)
```
