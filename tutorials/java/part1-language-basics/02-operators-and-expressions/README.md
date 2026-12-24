# Lesson 2: Operators and expressions

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 1, Java Basics**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part1-language-basics/02-operators-and-expressions/ex1 && java Demo.java && cd -
cd tutorials/java/part1-language-basics/02-operators-and-expressions/ex1-try-remove-the-cast && java Demo.java && cd -
cd tutorials/java/part1-language-basics/02-operators-and-expressions/ex1-try-short-circuit-guards-a-division-by-zero && java Demo.java && cd -
cd tutorials/java/part1-language-basics/02-operators-and-expressions/ex1-try-divide-by-zero-without-a-guard && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
each pays 33, remainder 1
each pays 33.333333333333336
stock 8
ok true
level 2
```

### `ex1-try-remove-the-cast`: Remove the cast

```
each pays 33, remainder 1
each pays 33
stock 8
ok true
level 2
```

### `ex1-try-short-circuit-guards-a-division-by-zero`: Short-circuit guards a division by zero

```
each pays 33, remainder 1
each pays 33.333333333333336
stock 8
ok true
level 2
false
```

### `ex1-try-divide-by-zero-without-a-guard`: Divide by zero without a guard (stops with an error on purpose)

```
each pays 33, remainder 1
each pays 33.333333333333336
stock 8
ok true
level 2
Exception in thread "main" java.lang.ArithmeticException: / by zero
	at Demo.main(Demo.java:16)
```
