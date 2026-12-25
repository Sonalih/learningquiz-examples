"""Session 1: how AWS decides Allow or Deny for one request.

A tiny model of IAM policy evaluation (identity policies only):
1. An explicit Deny that matches -> DENY, whatever else says Allow.
2. Otherwise an Allow that matches -> ALLOW.
3. Otherwise -> DENY (the default: nothing allowed it).
"""
from fnmatch import fnmatchcase

POLICIES = [
    {"Effect": "Allow", "Action": ["s3:*"], "Resource": ["arn:aws:s3:::tiffintrack-*"]},
    {"Effect": "Deny", "Action": ["s3:DeleteBucket", "s3:DeleteObject"],
     "Resource": ["arn:aws:s3:::tiffintrack-backups*"]},
    {"Effect": "Allow", "Action": ["dynamodb:GetItem", "dynamodb:Query"],
     "Resource": ["arn:aws:dynamodb:ap-south-1:*:table/orders"]},
]


def matches(statement, action, resource):
    return (any(fnmatchcase(action, a) for a in statement["Action"])
            and any(fnmatchcase(resource, r) for r in statement["Resource"]))


def decide(action, resource):
    hits = [s for s in POLICIES if matches(s, action, resource)]
    if any(s["Effect"] == "Deny" for s in hits):
        return "DENY", "explicit Deny"
    if any(s["Effect"] == "Allow" for s in hits):
        return "ALLOW", "an Allow matched"
    return "DENY", "nothing allowed it (implicit deny)"


REQUESTS = [
    ("s3:GetObject", "arn:aws:s3:::tiffintrack-menu-photos/paneer.jpg"),
    ("s3:DeleteObject", "arn:aws:s3:::tiffintrack-menu-photos/old.jpg"),
    ("s3:DeleteObject", "arn:aws:s3:::tiffintrack-backups/2026-12-24.sql"),
    ("dynamodb:Query", "arn:aws:dynamodb:ap-south-1:111122223333:table/orders"),
    ("dynamodb:DeleteTable", "arn:aws:dynamodb:ap-south-1:111122223333:table/orders"),
    ("ec2:RunInstances", "arn:aws:ec2:ap-south-1:111122223333:instance/*"),
]

if __name__ == "__main__":
    for action, resource in REQUESTS:
        result, why = decide(action, resource)
        print(f"{result:5}  {action:22} {resource.split(':::')[-1].split(':')[-1]:36} ({why})")
