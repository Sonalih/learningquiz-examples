# The last falafel

Two customers buy the last falafel at the same moment. The unsafe version checks the stock and then buys, so both get a confirmation; the safe version checks and buys in one atomic step with `AtomicInteger`.

A new example for the video **Session 3, Multithreading** (not from the tutorial). You need Java 21 or newer.

## How to run

From the top folder of the repo:

```bash
cd tutorials/java/multithreading/01-the-last-falafel
java Demo.java
```

## What you should see

```
--- Unsafe: check, then buy ---
Customer 1: confirmed! stock is now -1
Customer 2: confirmed! stock is now 0
--- Safe: check and buy in one atomic step ---
Customer 1: confirmed!
Customer 2: sorry, sold out
falafel left: 0
```

Note: The order of the two unsafe lines can change from run to run; both customers are always confirmed and the stock always ends below zero.
