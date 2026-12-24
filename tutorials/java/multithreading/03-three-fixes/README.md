# Three fixes

The same race fixed three ways: `synchronized`, `AtomicInteger` and `ReentrantLock`.

A new example for the video **Session 3, Multithreading** (not from the tutorial). You need Java 21 or newer.

## How to run

From the top folder of the repo:

```bash
cd tutorials/java/multithreading/03-three-fixes
java Demo.java
```

## What you should see

```
synchronized:  200000
AtomicInteger: 200000
ReentrantLock: 200000
```
