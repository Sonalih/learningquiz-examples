"""Session 1: keep the database password in Secrets Manager, never in the code."""
import json

import _path  # noqa: F401
from fake_aws import REGION

import boto3
from moto import mock_aws


@mock_aws
def main():
    sm = boto3.client("secretsmanager", region_name=REGION)

    # Done once by an admin (or by infrastructure as code), not by the app
    sm.create_secret(Name="tiffintrack/orders-db",
                     SecretString=json.dumps({"username": "orders_app", "password": "s3cret-from-the-vault"}))

    # What the app does when it starts: ask for the secret by name
    secret = json.loads(sm.get_secret_value(SecretId="tiffintrack/orders-db")["SecretString"])
    masked = secret["password"][:2] + "******"
    print(f"App connects as {secret['username']} with password {masked}")

    # Rotation: a new password is stored; the app picks it up next time it asks
    sm.put_secret_value(SecretId="tiffintrack/orders-db",
                        SecretString=json.dumps({"username": "orders_app", "password": "n3w-rotated-pass"}))
    versions = sm.list_secret_version_ids(SecretId="tiffintrack/orders-db")["Versions"]
    current = [v for v in versions if "AWSCURRENT" in v["VersionStages"]]
    print(f"After rotation: {len(versions)} versions kept, 1 marked current: {len(current) == 1}")
    print("The code never changed: it only knows the secret's name.")


if __name__ == "__main__":
    main()
