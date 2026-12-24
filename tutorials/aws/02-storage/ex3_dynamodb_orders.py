"""Session 2: DynamoDB, the pigeon-hole wall keyed by customer.

Partition key = customer, sort key = order id. One Query gets a customer's orders,
and a conditional write refuses to overwrite an order that already exists.
"""
import _path  # noqa: F401
from fake_aws import REGION

import boto3
from boto3.dynamodb.conditions import Key
from botocore.exceptions import ClientError
from moto import mock_aws


@mock_aws
def main():
    ddb = boto3.resource("dynamodb", region_name=REGION)
    table = ddb.create_table(
        TableName="orders", BillingMode="PAY_PER_REQUEST",
        KeySchema=[{"AttributeName": "customer", "KeyType": "HASH"},
                   {"AttributeName": "orderId", "KeyType": "RANGE"}],
        AttributeDefinitions=[{"AttributeName": "customer", "AttributeType": "S"},
                              {"AttributeName": "orderId", "AttributeType": "S"}])

    for customer, order_id, dish, rupees in [
            ("anil", "2026-12-24#001", "paneer tikka", 180), ("anil", "2026-12-25#004", "dal makhani", 150),
            ("fatima", "2026-12-25#002", "veg biryani", 200), ("anil", "2026-12-25#009", "chole", 120)]:
        table.put_item(Item={"customer": customer, "orderId": order_id, "dish": dish, "rupees": rupees})

    result = table.query(KeyConditionExpression=Key("customer").eq("anil") & Key("orderId").begins_with("2026-12-25"))
    print("Anil's orders today:")
    for item in result["Items"]:
        print(f"  {item['orderId']}  {item['dish']:12} Rs {item['rupees']}")

    try:
        table.put_item(Item={"customer": "anil", "orderId": "2026-12-25#004", "dish": "OVERWRITE", "rupees": 0},
                       ConditionExpression="attribute_not_exists(orderId)")
    except ClientError as e:
        print("Second write of order #004 refused:", e.response["Error"]["Code"])
    print("Order #004 is still:", table.get_item(Key={"customer": "anil", "orderId": "2026-12-25#004"})["Item"]["dish"])


if __name__ == "__main__":
    main()
