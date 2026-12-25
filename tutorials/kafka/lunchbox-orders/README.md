# Lunchbox orders on Kafka (Spring Kafka)

The code behind **Session 7, "The Orders That Vanished"**, of the Nibbo Java series. The till publishes every order to a Kafka topic; the kitchen reads the topic and cooks.

| Idea | Where |
|---|---|
| A topic with 3 partitions, so 3 kitchen workers cook at once | [KafkaConfig.java](src/main/java/com/learningquiz/lunchbox/kafka/KafkaConfig.java) |
| The producer: the **key** is the customer, so one customer's orders always go to the same partition and are cooked in order | [Till.java](src/main/java/com/learningquiz/lunchbox/kafka/Till.java) |
| The consumers: `@KafkaListener` in the `kitchen` consumer group | [Kitchen.java](src/main/java/com/learningquiz/lunchbox/kafka/Kitchen.java) |
| The fix for vanishing orders: a broken order is retried twice, then parked on the dead-letter topic `orders-dlt` for a person to check | KafkaConfig.java |

## How to run

You need **JDK 21 or newer** (see [How to run Java examples](../../../README.md#java-examples)). Nothing else: the Gradle wrapper (`gradlew`) downloads Gradle and the libraries the first time, which takes a few minutes.

The test starts a real Kafka broker inside the test itself, so you need nothing else:

```bash
cd tutorials/kafka/lunchbox-orders
./gradlew test          # on Windows: gradlew.bat test
```

To run the app against your own Kafka, start one with Docker (`docker compose up -d`, using [compose.yaml](compose.yaml)), then:

```bash
./gradlew bootRun
curl -X POST "localhost:8085/orders?customer=amara&orderId=A1&item=pad-thai&quantity=1"
curl localhost:8085/kitchen
```

## What you should see

From a real run on GitHub:

```text
=== 7 orders from 3 customers, one of them broken
till    -> A1,pad-thai,1 (key amara) went to partition 2, offset 0
kitchen <- cooked A1,pad-thai,1 (partition 2, offset 0)
till    -> L1,falafel-wrap,2 (key leo) went to partition 2, offset 1
kitchen <- cooked L1,falafel-wrap,2 (partition 2, offset 1)
till    -> A2,falafel-wrap,1 (key amara) went to partition 2, offset 2
kitchen <- cooked A2,falafel-wrap,1 (partition 2, offset 2)
till    -> P1,mystery-meal,1 (key priya) went to partition 1, offset 0
kitchen !! cannot cook P1,mystery-meal,1, throwing an error
till    -> L2,pad-thai,1 (key leo) went to partition 2, offset 3
kitchen <- cooked L2,pad-thai,1 (partition 2, offset 3)
kitchen <- cooked A3,jacket-potato,1 (partition 2, offset 4)
till    -> A3,jacket-potato,1 (key amara) went to partition 2, offset 4
till    -> P2,pad-thai,3 (key priya) went to partition 1, offset 1
kitchen !! cannot cook P1,mystery-meal,1, throwing an error
kitchen !! cannot cook P1,mystery-meal,1, throwing an error
manager <- dead letter to check by hand: P1,mystery-meal,1
kitchen <- cooked P2,pad-thai,3 (partition 1, offset 1)
cooked:       6 orders
dead letters: [P1,mystery-meal,1]
amara's orders, in cooking order: [A1,pad-thai,1, A2,falafel-wrap,1, A3,jacket-potato,1]
```

Every order is accounted for: 6 cooked, 1 parked, none lost. Two things to notice:

- Amara's three orders went to the same partition and were cooked in the order she placed them.
- Priya's second order (P2) is on the same partition as her broken one, so it waited until P1 had been retried and parked. Your partition numbers and the exact line order can differ from run to run.

Versions: Spring Boot 4.2, Spring Kafka 4, Kafka 4, Java 21.
