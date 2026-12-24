# Lesson 32: Text blocks and var

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 4, Java 8 to 25**.

## How to run

You need **Java 15 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part7-java-12-to-17/32-text-blocks-and-var/ex1 && java Demo.java && cd -
cd tutorials/java/part7-java-12-to-17/32-text-blocks-and-var/ex1-try-move-the-closing-quotes-left && java Demo.java && cd -
cd tutorials/java/part7-java-12-to-17/32-text-blocks-and-var/ex1-try-keep-a-trailing-space-with-s && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
{
  "name": "Aisha",
  "active": true
}
lines: 4, length: 40
SELECT id, name
FROM users
WHERE city = 'Pune'
one long line
```

### `ex1-try-move-the-closing-quotes-left`: Move the closing quotes left

```
    {
      "name": "Aisha",
      "active": true
    }
lines: 4, length: 56
SELECT id, name
FROM users
WHERE city = 'Pune'
one long line
```

### `ex1-try-keep-a-trailing-space-with-s`: Keep a trailing space with \s

```
{
  "name": "Aisha",
  "active": true 
}
lines: 4, length: 41
SELECT id, name
FROM users
WHERE city = 'Pune'
one long line
```
