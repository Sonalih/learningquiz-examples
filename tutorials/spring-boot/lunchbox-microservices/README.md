# Lunchbox microservices (Spring Boot 4)

The code behind **Session 5, "The Lunchtime Outage"**, of the Nibbo Java series. Lunchbox London's ordering system is split into three small services that talk over HTTP:

| Service | Port | What it does |
|---|---|---|
| `menu-service` | 8081 | Knows every dish, its price, and whether it is sold out |
| `order-service` | 8080 | Takes an order, asks the menu for the price, asks delivery for a rider, saves the order (JPA + H2 database) |
| `delivery-service` | 8083 | Gives each order a rider and an arrival time |

What the story teaches, and where it is in the code:

- **Timeouts on every call** ([HttpClients.java](order-service/src/main/java/com/learningquiz/lunchbox/order/HttpClients.java)): a slow service must not make the caller slow too.
- **Retry, but only what is worth retrying** ([MenuClient.java](order-service/src/main/java/com/learningquiz/lunchbox/order/MenuClient.java)): Spring Framework 7's `@Retryable` tries again on a timeout or 5xx, with a growing wait (100 ms, 200 ms). A 404 is a real answer, so it is never retried.
- **A clear answer when it is really down** ([OrderController.java](order-service/src/main/java/com/learningquiz/lunchbox/order/OrderController.java)): after the retries, the customer gets a fast `503 TRY_AGAIN` instead of a spinning app.
- **Don't flood the next service** ([DeliveryClient.java](order-service/src/main/java/com/learningquiz/lunchbox/order/DeliveryClient.java)): `@ConcurrencyLimit(4)`.
- **Health checks**: Spring Boot Actuator's `/actuator/health` on every service.

## How to run

You need **JDK 21 or newer** (see [How to run Java examples](../../../README.md#java-examples)). Nothing else: the Gradle wrapper (`gradlew`) downloads Gradle and the libraries the first time, which takes a few minutes.

Run the tests (they start the services and act out the story):

```bash
cd tutorials/spring-boot/lunchbox-microservices
./gradlew test          # on Windows: gradlew.bat test
```

Or start all three services, each in its own terminal, and order lunch yourself:

```bash
./gradlew :menu-service:bootRun
./gradlew :delivery-service:bootRun
./gradlew :order-service:bootRun

curl -X POST localhost:8080/orders -H "Content-Type: application/json" -d '{"item":"falafel-wrap","quantity":2}'
```

To act out the outage, stop `menu-service` (Ctrl+C) and order again. To make it slow instead, start it with `./gradlew :menu-service:bootRun --args='--menu.slow-ms=3000'`.

## What you should see

The order-service tests, from a real run on GitHub (tests can run in any order; here they are sorted by number):

```text
=== 1. A normal lunchtime order
POST /orders {"item":"falafel-wrap","quantity":2}
  menu call, attempt 1: GET /menu/falafel-wrap
-> 201 {"orderId":1,"status":"CONFIRMED","message":"Order placed.","totalPence":1300,"rider":"Aisha","etaMinutes":25}

=== 2. The menu service fails twice, then recovers
POST /orders {"item":"pad-thai","quantity":1}
  menu call, attempt 1: GET /menu/pad-thai
  menu call, attempt 2: GET /menu/pad-thai
  menu call, attempt 3: GET /menu/pad-thai
-> 201 {"orderId":2,"status":"CONFIRMED","message":"Order placed.","totalPence":820,"rider":"Aisha","etaMinutes":25}
  menu calls made: 3

=== 3. The lunchtime outage: the menu service is down
POST /orders {"item":"pad-thai","quantity":1}
  menu call, attempt 1: GET /menu/pad-thai
  menu call, attempt 2: GET /menu/pad-thai
  menu call, attempt 3: GET /menu/pad-thai
-> 503 {"orderId":null,"status":"TRY_AGAIN","message":"The menu is busy right now. Please try again in a minute.","totalPence":0,"rider":null,"etaMinutes":0}
  answered in 0.3 s, after 3 menu calls

=== 4. A dish that is not on the menu (404 is an answer, so no retry)
POST /orders {"item":"unicorn-pie","quantity":1}
  menu call, attempt 1: GET /menu/unicorn-pie
-> 404 {"orderId":null,"status":"NOT_ON_MENU","message":"unicorn-pie is not on the menu.","totalPence":0,"rider":null,"etaMinutes":0}

=== 5. A dish that is sold out today
POST /orders {"item":"jacket-potato","quantity":1}
  menu call, attempt 1: GET /menu/jacket-potato
-> 409 {"orderId":null,"status":"SOLD_OUT","message":"jacket-potato is sold out today.","totalPence":0,"rider":null,"etaMinutes":0}
```

In test 2 the stand-in menu fails twice, then works, so the order still goes through. In test 3 it never works: three tries, then a clear answer in under a second.

Versions: Spring Boot 4.2, Spring Framework 7.1, Java 21.
