# A race condition

Four threads add to one counter; `count++` is three steps (read, add, write), so updates get lost.

A new example for the video **Session 3, Multithreading** (not from the tutorial). You need Java 21 or newer.

## How to run

From the top folder of the repo:

```bash
cd tutorials/java/multithreading/02-race-condition
java Demo.java
```

## What you should see

```
expected 4000000, got 2133007
lost 1866993 updates (the number changes every run)
```

Note: The numbers change every run. On a single-core machine you may get lucky; run it again.
