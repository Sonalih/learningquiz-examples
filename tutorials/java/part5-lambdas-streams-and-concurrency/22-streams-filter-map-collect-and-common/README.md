# Lesson 22: Streams: filter, map, collect and common pitfalls

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 2, Collections and Streams**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part5-lambdas-streams-and-concurrency/22-streams-filter-map-collect-and-common/ex1 && java Demo.java && cd -
cd tutorials/java/part5-lambdas-streams-and-concurrency/22-streams-filter-map-collect-and-common/ex1-try-use-a-consumed-stream-a-second-time && java Demo.java && cd -
cd tutorials/java/part5-lambdas-streams-and-concurrency/22-streams-filter-map-collect-and-common/ex1-try-short-circuiting-findfirst-stops-early && java Demo.java && cd -
cd tutorials/java/part5-lambdas-streams-and-concurrency/22-streams-filter-map-collect-and-common/ex1-try-no-terminal-operation-so-nothing-runs && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
[FIG, KIWI, PLUM]
{3=[fig], 4=[kiwi, plum], 5=[apple], 6=[banana, cherry]}
[apple, fig, banana, kiwi, plum, cherry]
28
```

### `ex1-try-use-a-consumed-stream-a-second-time`: Use a consumed stream a second time (stops with an error on purpose)

```
[FIG, KIWI, PLUM]
{3=[fig], 4=[kiwi, plum], 5=[apple], 6=[banana, cherry]}
[apple, fig, banana, kiwi, plum, cherry]
28
Exception in thread "main" java.lang.IllegalStateException: stream has already been operated upon or closed
	at Demo.main(Demo.java:22)
```

### `ex1-try-short-circuiting-findfirst-stops-early`: Short-circuiting: findFirst stops early

```
[FIG, KIWI, PLUM]
{3=[fig], 4=[kiwi, plum], 5=[apple], 6=[banana, cherry]}
[apple, fig, banana, kiwi, plum, cherry]
28
peek apple
peek fig
peek banana
peek kiwi
```

### `ex1-try-no-terminal-operation-so-nothing-runs`: No terminal operation, so nothing runs

```
[FIG, KIWI, PLUM]
{3=[fig], 4=[kiwi, plum], 5=[apple], 6=[banana, cherry]}
[apple, fig, banana, kiwi, plum, cherry]
28
```
