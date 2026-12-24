"""Session 5, The Orders That Arrived Twice: SQS can deliver a message more than once.

The kitchen took an order but crashed before deleting it from the queue, so the
order came back. Naive code charges twice; idempotent code remembers order ids.
"""
import json

import _path  # noqa: F401
from fake_aws import REGION

import boto3
from botocore.exceptions import ClientError
from moto import mock_aws


def receive_twice(sqs, url):
    """Read the same message twice, as happens when a consumer fails to delete it in time."""
    first = sqs.receive_message(QueueUrl=url, MaxNumberOfMessages=1)["Messages"][0]
    sqs.change_message_visibility(QueueUrl=url, ReceiptHandle=first["ReceiptHandle"], VisibilityTimeout=0)
    second = sqs.receive_message(QueueUrl=url, MaxNumberOfMessages=1)["Messages"][0]
    return [first, second]


@mock_aws
def main():
    sqs = boto3.client("sqs", region_name=REGION)
    ddb = boto3.client("dynamodb", region_name=REGION)
    ddb.create_table(TableName="processed-orders", BillingMode="PAY_PER_REQUEST",
                     KeySchema=[{"AttributeName": "orderId", "KeyType": "HASH"}],
                     AttributeDefinitions=[{"AttributeName": "orderId", "AttributeType": "S"}])

    for label, idempotent in [("Naive kitchen", False), ("Idempotent kitchen", True)]:
        url = sqs.create_queue(QueueName=label.split()[0].lower())["QueueUrl"]
        sqs.send_message(QueueUrl=url, MessageBody=json.dumps({"orderId": f"{label[0]}-1001", "rupees": 180}))
        charged = 0
        print(label + ":")
        for msg in receive_twice(sqs, url):
            order = json.loads(msg["Body"])
            if idempotent:
                try:  # write the order id; refuse if it is already there
                    ddb.put_item(TableName="processed-orders", Item={"orderId": {"S": order["orderId"]}},
                                 ConditionExpression="attribute_not_exists(orderId)")
                except ClientError:
                    print(f"  got {order['orderId']} again -> already done, skip")
                    sqs.delete_message(QueueUrl=url, ReceiptHandle=msg["ReceiptHandle"])
                    continue
            charged += order["rupees"]
            print(f"  got {order['orderId']} -> charge Rs {order['rupees']}")
            sqs.delete_message(QueueUrl=url, ReceiptHandle=msg["ReceiptHandle"])
        print(f"  customer charged Rs {charged}")


if __name__ == "__main__":
    main()
