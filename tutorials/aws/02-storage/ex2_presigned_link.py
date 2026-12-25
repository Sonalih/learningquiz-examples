"""Session 2: share one photo for 10 minutes without making the bucket public."""
from urllib.parse import parse_qs, urlparse

import _path  # noqa: F401
from fake_aws import REGION

import boto3
from botocore.config import Config
from moto import mock_aws

BUCKET = "tiffintrack-menu-photos"


@mock_aws
def main():
    s3 = boto3.client("s3", region_name=REGION, config=Config(signature_version="s3v4"))
    s3.create_bucket(Bucket=BUCKET, CreateBucketConfiguration={"LocationConstraint": REGION})
    s3.put_public_access_block(Bucket=BUCKET, PublicAccessBlockConfiguration={
        "BlockPublicAcls": True, "IgnorePublicAcls": True, "BlockPublicPolicy": True, "RestrictPublicBuckets": True})
    s3.put_object(Bucket=BUCKET, Key="cooks/sunita/paneer-tikka.jpg", Body=b"photo")

    block = s3.get_public_access_block(Bucket=BUCKET)["PublicAccessBlockConfiguration"]
    print("Block Public Access on all 4 settings:", all(block.values()))

    url = s3.generate_presigned_url("get_object", ExpiresIn=600,
                                    Params={"Bucket": BUCKET, "Key": "cooks/sunita/paneer-tikka.jpg"})
    parts = urlparse(url)
    query = parse_qs(parts.query)
    print("Link host:   ", parts.netloc)
    print("Link path:   ", parts.path)
    print("Valid for:   ", query["X-Amz-Expires"][0], "seconds")
    print("Signed with: ", query["X-Amz-Algorithm"][0], "(change one letter and S3 refuses it)")


if __name__ == "__main__":
    main()
