# Lesson 10: Queue types: circular, deque, priority and blocking

The code from lesson 10 of the **Data Structures in Java and Python** tutorial on [learningquiz.in](https://learningquiz.in), where the lesson explains it step by step with animations.

Java: JDK 17 or newer, run each file directly with `java File.java`. Python: 3.10 or newer, standard library only.

### Java example 1: `java/ex1/Demo.java`

```bash
cd java/ex1
java Demo.java
```

What you should see:

```text
ring offers 1..4: true true true false
poll 1, offer 5: true, then 2 3 5
deque [a, b, c], pollLast c, pollFirst a
priority order: fix deploy backup-job
consumer total: 15
```

### Python example 1: `python/ex1.py`

```bash
cd python
python ex1.py
```

What you should see:

```text
ring offers 1..4: true true true false
poll 1, offer 5: true, then 2 3 5
deque ['a', 'b', 'c'] pop c popleft a
priority order: fix deploy backup-job
consumer total: 15
```
