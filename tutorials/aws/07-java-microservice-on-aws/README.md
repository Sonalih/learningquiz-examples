# From Laptop to Live: a Java microservice on AWS, end to end

The code behind **Session 7** of the Nibbo AWS series. TiffinTrack's ordering system (the order, menu and delivery services from the Java series, in [tutorials/spring-boot/lunchbox-microservices](../../spring-boot/lunchbox-microservices)) goes from a laptop to AWS.

| File | Step |
|---|---|
| [compose.yaml](compose.yaml) | 1. Run all three services and PostgreSQL on your laptop |
| [Dockerfile](../../spring-boot/lunchbox-microservices/Dockerfile) | 2. One image per service (built on a JDK, runs on a JRE, not as root) |
| [infra/](infra) | 3 to 8. AWS CDK in Java: images pushed to ECR, a VPC over 2 Availability Zones, ECS Fargate, a load balancer, RDS PostgreSQL with its password in Secrets Manager, an SQS queue with a dead-letter queue, auto scaling, a 5xx alarm |
| [OrderEvents.java](../../spring-boot/lunchbox-microservices/order-service/src/main/java/com/learningquiz/lunchbox/order/OrderEvents.java), [OrderQueueReader.java](../../spring-boot/lunchbox-microservices/delivery-service/src/main/java/com/learningquiz/lunchbox/delivery/OrderQueueReader.java) | 7. Orders tells SQS "order placed"; delivery reads it. Only switched on when a queue is configured, as on AWS |
| [deploy-workflow.yml](deploy-workflow.yml) | 9. GitHub Actions: test, then deploy, using a borrowed role (OIDC), no stored keys |

## Step 1: run it on your laptop

You need Docker. The first build takes a few minutes.

```bash
cd tutorials/aws/07-java-microservice-on-aws
docker compose up --build
curl -X POST localhost:8080/orders -H "Content-Type: application/json" -d '{"item":"falafel-wrap","quantity":2}'
docker compose down -v      # stop and remove everything
```

What you should see (from a real run on GitHub, which runs this on every change):

```text
SERVICE    IMAGE                                  STATUS
db         postgres:17                            Up 9 seconds
delivery   07-java-microservice-on-aws-delivery   Up 9 seconds
menu       07-java-microservice-on-aws-menu       Up 9 seconds
orders     07-java-microservice-on-aws-orders     Up 8 seconds

POST /orders falafel-wrap
{"orderId":1,"status":"CONFIRMED","message":"Order placed.","totalPence":1300,"rider":"Sam","etaMinutes":20}  -> HTTP 201
POST /orders pad-thai
{"orderId":2,"status":"CONFIRMED","message":"Order placed.","totalPence":1640,"rider":"Aisha","etaMinutes":25}  -> HTTP 201
POST /orders jacket-potato
{"orderId":null,"status":"SOLD_OUT","message":"jacket-potato is sold out today.","totalPence":0,"rider":null,"etaMinutes":0}  -> HTTP 409
POST /orders unicorn-pie
{"orderId":null,"status":"NOT_ON_MENU","message":"unicorn-pie is not on the menu.","totalPence":0,"rider":null,"etaMinutes":0}  -> HTTP 404

saved in PostgreSQL:
 id |     item     | quantity | total_pence | rider
----+--------------+----------+-------------+-------
  1 | falafel-wrap |        2 |        1300 | Sam
  2 | pad-thai     |        2 |        1640 | Aisha
```

## Steps 2 to 8: check the AWS plan, no account needed

The CDK code writes a CloudFormation template (AWS's build plan). The tests build that template and check it, without touching AWS. You need JDK 21 or newer and Node.js (CDK uses it under the hood).

```bash
cd tutorials/aws/07-java-microservice-on-aws/infra
./gradlew test          # on Windows: gradlew.bat test
```

What you should see:

```text
Resources in the template:
  AWS::EC2::VPC                                1
  AWS::EC2::Subnet                             4
  AWS::EC2::NatGateway                         1
  AWS::ECS::Cluster                            1
  AWS::ECS::Service                            3
  AWS::ElasticLoadBalancingV2::LoadBalancer    1
  AWS::RDS::DBInstance                         1
  AWS::SecretsManager::Secret                  1
  AWS::SQS::Queue                              2
  AWS::CloudWatch::Alarm                       1
  AWS::ApplicationAutoScaling::ScalingPolicy   1
Database: PostgreSQL, not public, removed by cdk destroy
Orders gets SPRING_DATASOURCE_PASSWORD from Secrets Manager, not from the code
Orders queue: after 3 failed tries a message moves to the dead-letter queue
```

## Deploy to your own AWS account (costs money)

**This creates real resources that are billed by the hour**: the NAT gateway, the load balancer, the database and 4 Fargate tasks. Expect a few dollars for an afternoon. Always do step 10 when you finish.

You need an AWS account, the AWS CLI signed in (`aws configure sso`), Docker, JDK 21+ and Node.js.

```bash
cd tutorials/aws/07-java-microservice-on-aws/infra
npx aws-cdk@2 bootstrap      # once per account and region
npx aws-cdk@2 deploy         # builds the 3 images, pushes them to ECR, creates everything (about 15 minutes)
```

It prints `Lunchbox.OrdersUrl`. Order a lunch:

```bash
curl -X POST <OrdersUrl>/orders -H "Content-Type: application/json" -d '{"item":"pad-thai","quantity":1}'
```

In the AWS console: ECS shows 3 services, CloudWatch Logs shows "delivery: got from the queue ..." for each order, and SQS shows the queue and its dead-letter queue.

On Windows, change `cdk.json` to `"app": "gradlew.bat -q run"`.

## Step 9: deploy on every push

Copy [deploy-workflow.yml](deploy-workflow.yml) into your own repository as `.github/workflows/deploy.yml`. Its comments list the one-time setup: GitHub signs in to AWS through OpenID Connect and borrows a role for each run, so no AWS key is ever stored in GitHub.

## Step 10: tear it all down

```bash
cd tutorials/aws/07-java-microservice-on-aws/infra
npx aws-cdk@2 destroy
```

This removes everything the stack created, the database included (no final snapshot: it is a teaching stack). Then check **Billing > Bills** the next day. Container images that CDK pushed stay in the CDK asset repository in ECR; delete them there if you want to remove every trace.

Versions: Spring Boot 4.2, Java 21, AWS CDK 2, PostgreSQL 17 locally and 16 on RDS.
