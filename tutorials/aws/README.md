# AWS examples

The code behind the **Nibbo AWS one-hour series**. TiffinTrack, a Mumbai lunchbox-delivery app, goes national, and every session fixes one disaster.

| Folder | Session | What runs |
|---|---|---|
| [01-security](01-security) | 1, The Leaked Key | leaked-key drill, "Deny always wins", Secrets Manager |
| [02-storage](02-storage) | 2, The Photo That Was Gone | S3 versioning restore, presigned link, DynamoDB orders |
| [03-networking](03-networking) | 3, The App Nobody Could Reach | VPC subnet planner, route checker and NAT fix |
| [04-compute](04-compute) | 4, The Diwali Rush | Lambda handler, Auto Scaling on Diwali evening, pricing options |
| [05-messaging](05-messaging) | 5, The Orders That Arrived Twice | duplicate SQS delivery and the idempotent fix, dead-letter queue |
| [06-ops-cost](06-ops-cost) | 6, The 3 a.m. Bill | CloudWatch error alarm, cost report by tag |
| [07-java-microservice-on-aws](07-java-microservice-on-aws) | 7, From Laptop to Live | the Java practical: Docker, AWS CDK in Java, ECS Fargate, RDS, SQS, deploy pipeline |

## How to run

Sessions 1 to 6 are Python. They use **moto**, a fake AWS that runs on your laptop, so you need **no AWS account** and **nothing is billed**. Every script sets fake credentials itself, so it never touches a real AWS account, even if you have one set up.

```bash
pip install -r tutorials/aws/requirements.txt
cd tutorials/aws/01-security
python ex1_leaked_key_drill.py
```

Run them all from the top folder: `python run_all.py tutorials/aws`.

Session 7 is a Java project; it has its own README with the steps, including the one that deploys to a real AWS account (which costs money) and the one that removes everything again.
