# Session 1, The Leaked Key

Examples for the **Security: identity, encryption, detection** session of the Nibbo AWS series. They run against moto, a fake AWS on your laptop: no AWS account, no cost. Setup is in the [AWS examples README](../README.md#how-to-run).

## ex1_leaked_key_drill.py

The first 15 minutes after an access key leaks: find whose key it is, switch it off, block the user with an explicit Deny, replace keys with a role that lends temporary credentials, delete the key. (The key id is random, so yours differs.)

```bash
cd tutorials/aws/01-security
python ex1_leaked_key_drill.py
```

What you should see:

```text
02:10  Alert: key AKIARZPU... found in a public GitHub repo
02:11  The key belongs to IAM user 'ravi', status Active
02:12  Key switched off -> Inactive
02:13  Added an explicit Deny on everything for the user, while we investigate
02:14  Next: read CloudTrail for every call made with this key, stop what it started
02:23  Created role 'tiffintrack-orders-app': temporary credentials, read menu photos only
02:25  Leaked key deleted, admin rights removed. Keys left for ravi: 0
```

## ex2_deny_always_wins.py

How AWS decides Allow or Deny: an explicit Deny beats any Allow, and anything nothing allowed is denied.

```bash
cd tutorials/aws/01-security
python ex2_deny_always_wins.py
```

What you should see:

```text
ALLOW  s3:GetObject           tiffintrack-menu-photos/paneer.jpg   (an Allow matched)
ALLOW  s3:DeleteObject        tiffintrack-menu-photos/old.jpg      (an Allow matched)
DENY   s3:DeleteObject        tiffintrack-backups/2026-12-24.sql   (explicit Deny)
ALLOW  dynamodb:Query         table/orders                         (an Allow matched)
DENY   dynamodb:DeleteTable   table/orders                         (nothing allowed it (implicit deny))
DENY   ec2:RunInstances       instance/*                           (nothing allowed it (implicit deny))
```

## ex3_secrets_manager.py

The database password lives in Secrets Manager. The app knows only the secret's name, so rotating the password needs no code change.

```bash
cd tutorials/aws/01-security
python ex3_secrets_manager.py
```

What you should see:

```text
App connects as orders_app with password s3******
After rotation: 2 versions kept, 1 marked current: True
The code never changed: it only knows the secret's name.
```
