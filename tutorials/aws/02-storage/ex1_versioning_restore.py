"""Session 2, The Photo That Was Gone: S3 versioning brings back a deleted photo."""
import _path  # noqa: F401
from fake_aws import REGION

import boto3
from moto import mock_aws

BUCKET = "tiffintrack-menu-photos"


@mock_aws
def main():
    s3 = boto3.client("s3", region_name=REGION)
    s3.create_bucket(Bucket=BUCKET, CreateBucketConfiguration={"LocationConstraint": REGION})
    s3.put_bucket_versioning(Bucket=BUCKET, VersioningConfiguration={"Status": "Enabled"})

    s3.put_object(Bucket=BUCKET, Key="cooks/sunita/paneer-tikka.jpg", Body=b"photo v1")
    s3.put_object(Bucket=BUCKET, Key="cooks/sunita/paneer-tikka.jpg", Body=b"photo v2, better light")
    s3.put_object(Bucket=BUCKET, Key="cooks/sunita/dal-makhani.jpg", Body=b"dal photo")
    print("Photos uploaded:", [o["Key"] for o in s3.list_objects_v2(Bucket=BUCKET)["Contents"]])

    # The cleanup script with the wrong prefix: deletes every photo of cook Sunita
    for obj in s3.list_objects_v2(Bucket=BUCKET, Prefix="cooks/sunita/")["Contents"]:
        s3.delete_object(Bucket=BUCKET, Key=obj["Key"])
    print("After the cleanup script:", s3.list_objects_v2(Bucket=BUCKET).get("KeyCount", 0), "photos visible")

    # With versioning a delete only adds a "delete marker" on top. Remove the markers:
    versions = s3.list_object_versions(Bucket=BUCKET, Prefix="cooks/sunita/")
    print(f"Hidden underneath: {len(versions['Versions'])} versions, {len(versions['DeleteMarkers'])} delete markers")
    for marker in versions["DeleteMarkers"]:
        s3.delete_object(Bucket=BUCKET, Key=marker["Key"], VersionId=marker["VersionId"])

    for obj in s3.list_objects_v2(Bucket=BUCKET)["Contents"]:
        body = s3.get_object(Bucket=BUCKET, Key=obj["Key"])["Body"].read().decode()
        print(f"Restored: {obj['Key']:32} -> {body!r}")


if __name__ == "__main__":
    main()
