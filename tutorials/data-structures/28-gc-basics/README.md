# Lesson 28: Garbage collection: how Java and Python free memory

The code from lesson 28 of the **Data Structures in Java and Python** tutorial on [learningquiz.in](https://learningquiz.in), where the lesson explains it step by step with animations.

Java: JDK 17 or newer, run each file directly with `java File.java`. Python: 3.10 or newer, standard library only.

### Java example 1: `java/ex1/Demo.java`

```bash
cd java/ex1
java Demo.java
```

What you should see:

```text
kept:  [A, B, C]
swept: [D, E]  (a cycle is still garbage)
```

### Python example 1: `python/ex1.py`

```bash
cd python
python ex1.py
```

What you should see:

```text
plain object freed at once: True
cycle still alive after del: True
cycle freed after gc.collect(): True
```
