# Lesson 25: Dates and times with java.time

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 4, Java 8 to 25**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part5-lambdas-streams-and-concurrency/25-dates-and-times-with-java-time/ex1 && java Demo.java && cd -
cd tutorials/java/part5-lambdas-streams-and-concurrency/25-dates-and-times-with-java-time/ex1-try-start-at-the-end-of-january-in-a-leap && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
2025-04-30
P34Y10M11D
PT8H30M
2025-06-01T09:00+02:00[Europe/Paris] -> 2025-06-01T16:00
true 2025-06-01T08:00:00Z
31 Mar 2025
MONDAY
```

### `ex1-try-start-at-the-end-of-january-in-a-leap`: Start at the end of January in a leap year

```
2024-02-29
P33Y8M11D
PT8H30M
2025-06-01T09:00+02:00[Europe/Paris] -> 2025-06-01T16:00
true 2025-06-01T08:00:00Z
31 Jan 2024
WEDNESDAY
```
