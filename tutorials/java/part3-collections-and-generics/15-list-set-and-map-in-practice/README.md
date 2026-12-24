# Lesson 15: List, Set, and Map in practice

From the **Java tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 2, Collections and Streams**.

## How to run

You need **Java 17 or newer** (`java -version`). First-time setup is in the [main README](../../../../README.md#java-examples). Each program is one file, `Demo.java`, which Java can run directly. From the top folder of the repo:

```bash
cd tutorials/java/part3-collections-and-generics/15-list-set-and-map-in-practice/ex1 && java Demo.java && cd -
cd tutorials/java/part3-collections-and-generics/15-list-set-and-map-in-practice/ex1-try-a-missing-key-gives-null && java Demo.java && cd -
cd tutorials/java/part3-collections-and-generics/15-list-set-and-map-in-practice/ex1-try-hashset-does-not-promise-insertion-order && java Demo.java && cd -
```

Each `ex` folder is the lesson's program; each `-try-` folder is one of its "try this change" versions. Folders marked *stops with an error on purpose* end with an exception: that is what they teach. Java also prints a few lines from inside its own library (`at java.base/...`) that the tutorial leaves out.

## What you should see

### `ex1`: Original

```
[jam, honey, jam], second item: honey
[jam, honey], added jam again? false
tea 7, coffee 0
{h=[honey], j=[jam, jam]}
```

### `ex1-try-a-missing-key-gives-null`: A missing key gives null

```
[jam, honey, jam], second item: honey
[jam, honey], added jam again? false
tea 7, coffee null
{h=[honey], j=[jam, jam]}
```

### `ex1-try-hashset-does-not-promise-insertion-order`: HashSet does not promise insertion order

```
[jam, honey, jam], second item: honey
[honey, jam], added jam again? false
tea 7, coffee 0
{h=[honey], j=[jam, jam]}
```
