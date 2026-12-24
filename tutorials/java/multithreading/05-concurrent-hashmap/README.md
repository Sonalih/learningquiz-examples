# HashMap vs ConcurrentHashMap

Four tills count orders per city at the same time. A plain `HashMap` loses counts (or worse); `ConcurrentHashMap.merge` is exact.

A new example for the video **Session 3, Multithreading** (not from the tutorial). You need Java 21 or newer.

## How to run

From the top folder of the repo:

```bash
cd tutorials/java/multithreading/05-concurrent-hashmap
java Demo.java
```

## What you should see

```
HashMap:           {Camden=40398, Shoreditch=48728, Soho=48662}
ConcurrentHashMap: {Camden=50000, Shoreditch=50000, Soho=50000}
Each city should have 50000.
```

Note: The HashMap numbers change every run.
