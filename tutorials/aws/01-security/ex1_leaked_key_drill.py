"""Session 1, The Leaked Key: the first 15 minutes after an access key leaks.

Ravi's access key sat in a public GitHub repo for 11 minutes. The drill:
find the key, switch it off, block the user, then replace keys with a role.
"""
import json

import _path  # noqa: F401  (lets us import fake_aws from the folder above)
from fake_aws import REGION

import boto3
from moto import mock_aws

@mock_aws
def main():
    iam = boto3.client("iam", region_name=REGION)

    # Before: Ravi has a long-lived access key, and admin rights "to save time"
    iam.create_user(UserName="ravi")
    admin = {"Version": "2012-10-17", "Statement": [{"Effect": "Allow", "Action": "*", "Resource": "*"}]}
    iam.put_user_policy(UserName="ravi", PolicyName="admin-to-save-time", PolicyDocument=json.dumps(admin))
    key = iam.create_access_key(UserName="ravi")["AccessKey"]
    leaked = key["AccessKeyId"]
    print(f"02:10  Alert: key {leaked[:8]}... found in a public GitHub repo")

    # Minute 1: whose key is it?
    for user in iam.list_users()["Users"]:
        for k in iam.list_access_keys(UserName=user["UserName"])["AccessKeyMetadata"]:
            if k["AccessKeyId"] == leaked:
                owner = user["UserName"]
                print(f"02:11  The key belongs to IAM user '{owner}', status {k['Status']}")

    # Minute 2: switch the key off (Inactive, not deleted yet: we still want to read what it did)
    iam.update_access_key(UserName=owner, AccessKeyId=leaked, Status="Inactive")
    status = iam.list_access_keys(UserName=owner)["AccessKeyMetadata"][0]["Status"]
    print(f"02:12  Key switched off -> {status}")

    # Minute 3: a Deny on everything for this user. Deny always wins over Allow.
    deny_all = {"Version": "2012-10-17",
                "Statement": [{"Effect": "Deny", "Action": "*", "Resource": "*"}]}
    iam.put_user_policy(UserName=owner, PolicyName="incident-deny-all", PolicyDocument=json.dumps(deny_all))
    print("02:13  Added an explicit Deny on everything for the user, while we investigate")

    # Minutes 4-12: in real AWS you now read CloudTrail for every call this key made,
    # and stop anything it started (in the story: 40 crypto-mining servers).
    print("02:14  Next: read CloudTrail for every call made with this key, stop what it started")

    # Minute 13: the fix that lasts: no long-lived keys. The app gets a role it borrows for 1 hour.
    trust = {"Version": "2012-10-17", "Statement": [{
        "Effect": "Allow", "Principal": {"Service": "ecs-tasks.amazonaws.com"}, "Action": "sts:AssumeRole"}]}
    role = iam.create_role(RoleName="tiffintrack-orders-app", AssumeRolePolicyDocument=json.dumps(trust),
                           MaxSessionDuration=3600)["Role"]
    least = {"Version": "2012-10-17", "Statement": [{
        "Effect": "Allow", "Action": ["s3:GetObject"], "Resource": "arn:aws:s3:::tiffintrack-menu-photos/*"}]}
    iam.put_role_policy(RoleName=role["RoleName"], PolicyName="read-menu-photos", PolicyDocument=json.dumps(least))
    print(f"02:23  Created role '{role['RoleName']}': temporary credentials, read menu photos only")

    # Minute 15: remove the leaked key for good, and the admin rights it never needed
    iam.delete_access_key(UserName=owner, AccessKeyId=leaked)
    iam.delete_user_policy(UserName=owner, PolicyName="admin-to-save-time")
    left = iam.list_access_keys(UserName=owner)["AccessKeyMetadata"]
    print(f"02:25  Leaked key deleted, admin rights removed. Keys left for {owner}: {len(left)}")


if __name__ == "__main__":
    main()
