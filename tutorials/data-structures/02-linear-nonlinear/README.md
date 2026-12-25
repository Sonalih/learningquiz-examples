# Lesson 2: Linear and non-linear structures, and the five core operations

The code from lesson 2 of the **Data Structures in Java and Python** tutorial on [learningquiz.in](https://learningquiz.in), where the lesson explains it step by step with animations.

Java: JDK 17 or newer, run each file directly with `java File.java`. Python: 3.10 or newer, standard library only.

### Java example 1: `java/ex1/Demo.java`

```bash
cd java/ex1
java Demo.java
```

What you should see:

```text
linear: Ann -> Bo -> Cy -> Di
tree:
  Ann
    Bo
      Di
      Ed
    Cy
graph:
  Ann knows [Bo, Cy]
  Bo knows [Ann, Di]
  Cy knows [Ann, Di]
  Di knows [Bo, Cy]
```

### Python example 1: `python/ex1.py`

```bash
cd python
python ex1.py
```

What you should see:

```text
linear: Ann -> Bo -> Cy -> Di
tree:
  Ann
    Bo
      Di
      Ed
    Cy
graph:
  Ann knows ['Bo', 'Cy']
  Bo knows ['Ann', 'Di']
  Cy knows ['Ann', 'Di']
  Di knows ['Bo', 'Cy']
```
