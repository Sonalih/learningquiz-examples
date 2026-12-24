# Lesson 27: The standard HTTP Client

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 4, Java 8 to 25**.

## How to run

You need **Java 11 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part6-java-11/27-the-standard-http-client/ex1 && java Demo.java && cd -
cd tutorials/java/part6-java-11/27-the-standard-http-client/ex1-try-ask-for-a-page-that-does-not-exist && java Demo.java && cd -
cd tutorials/java/part6-java-11/27-the-standard-http-client/ex1-try-three-calls-at-the-same-time && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
200 Hello from the server
```

### `ex1-try-ask-for-a-page-that-does-not-exist`: Ask for a page that does not exist

```
404 <h1>404 Not Found</h1>No context found for request
```

### `ex1-try-three-calls-at-the-same-time`: Three calls at the same time

```
200 Hello from the server
200 Hello from the server
200 Hello from the server
```
