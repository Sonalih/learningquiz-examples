"""Shared setup for the AWS examples: they talk to moto, a fake AWS that runs on your laptop.

Nothing here reaches the real AWS, so you need no account and nothing is billed.
"""
import os

# moto accepts any credentials; set fake ones so a real profile on your laptop is never used
for name, value in {
    "AWS_ACCESS_KEY_ID": "testing",
    "AWS_SECRET_ACCESS_KEY": "testing",
    "AWS_SESSION_TOKEN": "testing",
    "AWS_DEFAULT_REGION": "ap-south-1",  # Mumbai
}.items():
    os.environ[name] = value
os.environ.pop("AWS_PROFILE", None)

REGION = "ap-south-1"
