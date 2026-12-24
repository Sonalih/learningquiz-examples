# Java tutorial: examples

Every program from the **Java tutorial** on [learningquiz.in](https://learningquiz.in) (45 lessons, Java basics to Java 25), one folder per lesson, plus [extra multithreading examples](multithreading). These are the code behind the videos **Sessions 1 to 4** of the Nibbo Java series.

## How to run

You need a JDK (Java 21 runs lessons 1 to 40; lessons 41 to 45 need Java 25). Setup is in the [main README](../../README.md#java-examples). Every program is a single file, `Demo.java`, so no build tool is needed:

```bash
cd tutorials/java/part1-language-basics/01-variables-primitive-types-and-var/ex1
java Demo.java
```

Run them all from the top folder: `python run_all.py tutorials/java`. Programs that need a newer Java than yours are skipped, with a note.

In each lesson folder, `ex1` is the lesson's program and each `ex1-try-...` folder is one of its "try this change" versions. Some stop with an exception on purpose; their README says so. The last lines of each `Demo.java` say which Java version it needs.

## Videos

| Video | Lessons |
|---|---|
| Session 1, Java Basics | 1 to 13, 19, 20 |
| Session 2, Collections and Streams | 14 to 18, 21 to 23, 39 |
| Session 3, Multithreading | 24, 38, 44 + [multithreading](multithreading) |
| Session 4, Java 8 to 25 | 25 to 37, 40 to 43, 45 |

## Lessons

| # | Lesson | Programs | Video |
|---|---|---|---|
| 1 | [Variables, primitive types, and var](part1-language-basics/01-variables-primitive-types-and-var) | 3 | Session 1, Java Basics |
| 2 | [Operators and expressions](part1-language-basics/02-operators-and-expressions) | 4 | Session 1, Java Basics |
| 3 | [Control flow: if, and the classic switch](part1-language-basics/03-control-flow-if-and-the-classic-switch) | 3 | Session 1, Java Basics |
| 4 | [Loops: for, while, and enhanced for-each](part1-language-basics/04-loops-for-while-and-enhanced-for-each) | 3 | Session 1, Java Basics |
| 5 | [Arrays and Strings](part1-language-basics/05-arrays-and-strings) | 3 | Session 1, Java Basics |
| 6 | [Strings in depth: immutability, the pool and StringBuilder](part1-language-basics/06-strings-in-depth-immutability-the-pool-and) | 2 | Session 1, Java Basics |
| 7 | [Classes, objects, and constructors](part2-objects-and-classes/07-classes-objects-and-constructors) | 2 | Session 1, Java Basics |
| 8 | [Stack, heap and references: what a variable really holds](part2-objects-and-classes/08-stack-heap-and-references-what-a-variable) | 3 | Session 1, Java Basics |
| 9 | [Encapsulation with access modifiers](part2-objects-and-classes/09-encapsulation-with-access-modifiers) | 2 | Session 1, Java Basics |
| 10 | [Inheritance and super](part2-objects-and-classes/10-inheritance-and-super) | 2 | Session 1, Java Basics |
| 11 | [Polymorphism: overriding vs overloading](part2-objects-and-classes/11-polymorphism-overriding-vs-overloading) | 2 | Session 1, Java Basics |
| 12 | [Interfaces, abstract classes, and default methods](part2-objects-and-classes/12-interfaces-abstract-classes-and-default) | 2 | Session 1, Java Basics |
| 13 | [Value classes: equals, hashCode, toString and immutability](part2-objects-and-classes/13-value-classes-equals-hashcode-tostring-and) | 2 | Session 1, Java Basics |
| 14 | [The Collections Framework hierarchy](part3-collections-and-generics/14-the-collections-framework-hierarchy) | 3 | Session 2, Collections and Streams |
| 15 | [List, Set, and Map in practice](part3-collections-and-generics/15-list-set-and-map-in-practice) | 3 | Session 2, Collections and Streams |
| 16 | [Generics and type safety](part3-collections-and-generics/16-generics-and-type-safety) | 2 | Session 2, Collections and Streams |
| 17 | [Iterators, for-each, and ConcurrentModificationException](part3-collections-and-generics/17-iterators-for-each-and) | 3 | Session 2, Collections and Streams |
| 18 | [Comparable vs Comparator](part3-collections-and-generics/18-comparable-vs-comparator) | 2 | Session 2, Collections and Streams |
| 19 | [Exception handling: try, catch, finally, and try-with-resources](part4-exceptions/19-exception-handling-try-catch-finally-and-try) | 2 | Session 1, Java Basics |
| 20 | [Checked vs unchecked exceptions](part4-exceptions/20-checked-vs-unchecked-exceptions) | 1 | Session 1, Java Basics |
| 21 | [Lambdas, functional interfaces and method references](part5-lambdas-streams-and-concurrency/21-lambdas-functional-interfaces-and-method) | 2 | Session 2, Collections and Streams |
| 22 | [Streams: filter, map, collect and common pitfalls](part5-lambdas-streams-and-concurrency/22-streams-filter-map-collect-and-common) | 4 | Session 2, Collections and Streams |
| 23 | [Optional done right](part5-lambdas-streams-and-concurrency/23-optional-done-right) | 2 | Session 2, Collections and Streams |
| 24 | [Threads, ExecutorService and CompletableFuture](part5-lambdas-streams-and-concurrency/24-threads-executorservice-and-completablefuture) | 2 | Session 3, Multithreading |
| 25 | [Dates and times with java.time](part5-lambdas-streams-and-concurrency/25-dates-and-times-with-java-time) | 2 | Session 4, Java 8 to 25 |
| 26 | [New String methods and one-call file reading](part6-java-11/26-new-string-methods-and-one-call-file-reading) | 3 | Session 4, Java 8 to 25 |
| 27 | [The standard HTTP Client](part6-java-11/27-the-standard-http-client) | 3 | Session 4, Java 8 to 25 |
| 28 | [var in lambdas, running source files and platform changes](part6-java-11/28-var-in-lambdas-running-source-files-and) | 2 | Session 4, Java 8 to 25 |
| 29 | [Switch expressions](part7-java-12-to-17/29-switch-expressions) | 3 | Session 4, Java 8 to 25 |
| 30 | [Records: concise, immutable data carriers](part7-java-12-to-17/30-records-concise-immutable-data-carriers) | 3 | Session 4, Java 8 to 25 |
| 31 | [Sealed classes and pattern matching for instanceof](part7-java-12-to-17/31-sealed-classes-and-pattern-matching-for) | 3 | Session 4, Java 8 to 25 |
| 32 | [Text blocks and var](part7-java-12-to-17/32-text-blocks-and-var) | 3 | Session 4, Java 8 to 25 |
| 33 | [New library methods in Java 12 to 17](part7-java-12-to-17/33-new-library-methods-in-java-12-to-17) | 3 | Session 4, Java 8 to 25 |
| 34 | [Strong encapsulation and removed features in Java 17](part7-java-12-to-17/34-strong-encapsulation-and-removed-features-in) | 2 | Session 4, Java 8 to 25 |
| 35 | [Moving from Java 11 to Java 17](part7-java-12-to-17/35-moving-from-java-11-to-java-17) | checklist | Session 4, Java 8 to 25 |
| 36 | [Pattern matching for switch](part8-java-21/36-pattern-matching-for-switch) | 3 | Session 4, Java 8 to 25 |
| 37 | [Record patterns, nested patterns and guards](part8-java-21/37-record-patterns-nested-patterns-and-guards) | 3 | Session 4, Java 8 to 25 |
| 38 | [Virtual threads: thread-per-request at scale](part8-java-21/38-virtual-threads-thread-per-request-at-scale) | 3 | Session 3, Multithreading |
| 39 | [Sequenced collections: first, last and reversed](part8-java-21/39-sequenced-collections-first-last-and-reversed) | 3 | Session 2, Collections and Streams |
| 40 | [Previews, ZGC and handy small additions](part8-java-21/40-previews-zgc-and-handy-small-additions) | 3 | Session 4, Java 8 to 25 |
| 41 | [Unnamed variables and patterns, and what is still preview](part9-java-22-to-25/41-unnamed-variables-and-patterns-and-what-is) | 3 | Session 4, Java 8 to 25 |
| 42 | [Flexible constructor bodies](part9-java-22-to-25/42-flexible-constructor-bodies) | 3 | Session 4, Java 8 to 25 |
| 43 | [Compact source files, instance main and module imports](part9-java-22-to-25/43-compact-source-files-instance-main-and-module) | 2 | Session 4, Java 8 to 25 |
| 44 | [Scoped values and stream gatherers](part9-java-22-to-25/44-scoped-values-and-stream-gatherers) | 3 | Session 3, Multithreading |
| 45 | [Platform changes since Java 21](part9-java-22-to-25/45-platform-changes-since-java-21) | 3 | Session 4, Java 8 to 25 |
