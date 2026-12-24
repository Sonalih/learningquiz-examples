# A deadlock

Two cooks each hold one pan and wait for the other's. Java's `ThreadMXBean` finds the deadlock, and the program explains the fix.

A new example for the video **Session 3, Multithreading** (not from the tutorial). You need Java 21 or newer.

## How to run

From the top folder of the repo:

```bash
cd tutorials/java/multithreading/04-deadlock
java Demo.java
```

## What you should see

```
Deadlock! 2 threads are waiting for each other:
  Cook 1 waits for a pan held by Cook 2
  Cook 2 waits for a pan held by Cook 1
Fix: every cook picks up the pans in the same order (frying pan first).
```
