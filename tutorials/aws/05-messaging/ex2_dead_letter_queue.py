"""Session 5: a dead-letter queue catches the order nobody can process."""
import json

import _path  # noqa: F401
from fake_aws import REGION

import boto3
from moto import mock_aws


@mock_aws
def main():
    sqs = boto3.client("sqs", region_name=REGION)
    dlq_url = sqs.create_queue(QueueName="orders-dlq")["QueueUrl"]
    dlq_arn = sqs.get_queue_attributes(QueueUrl=dlq_url, AttributeNames=["QueueArn"])["Attributes"]["QueueArn"]
    url = sqs.create_queue(QueueName="orders", Attributes={
        "VisibilityTimeout": "0",  # 0 so the demo is instant; real queues use 30 s or more
        "RedrivePolicy": json.dumps({"deadLetterTargetArn": dlq_arn, "maxReceiveCount": "3"})})["QueueUrl"]

    for body in ["order 2001: veg biryani", "order 2002: ??? (corrupted)", "order 2003: chole"]:
        sqs.send_message(QueueUrl=url, MessageBody=body)

    for _ in range(6):
        for msg in sqs.receive_message(QueueUrl=url, MaxNumberOfMessages=10).get("Messages", []):
            if "???" in msg["Body"]:
                print(f"kitchen: cannot read '{msg['Body']}', leaving it (try again later)")
                continue
            print(f"kitchen: cooked '{msg['Body']}'")
            sqs.delete_message(QueueUrl=url, ReceiptHandle=msg["ReceiptHandle"])

    parked = sqs.receive_message(QueueUrl=dlq_url, MaxNumberOfMessages=10).get("Messages", [])
    print("Dead-letter queue now holds:", [m["Body"] for m in parked])
    print("Main queue is empty:", "Messages" not in sqs.receive_message(QueueUrl=url))


if __name__ == "__main__":
    main()
