# Lesson 16: Generics and type safety

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 2, Collections and Streams**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part3-collections-and-generics/16-generics-and-type-safety/ex1 && java Demo.java && cd -
cd tutorials/java/part3-collections-and-generics/16-generics-and-type-safety/ex1-try-read-the-integer-as-a-string && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
tea 9 pear
6.5
stored without complaint: [42]
```

### `ex1-try-read-the-integer-as-a-string`: Read the integer as a String (stops with an error on purpose)

```
tea 9 pear
6.5
stored without complaint: [42]
Exception in thread "main" java.lang.ClassCastException: class java.lang.Integer cannot be cast to class java.lang.String (java.lang.Integer and java.lang.String are in module java.base of loader 'bootstrap')
	at Demo.main(Demo.java:33)
```
