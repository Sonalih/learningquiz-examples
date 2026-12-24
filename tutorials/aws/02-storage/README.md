# Session 2, The Photo That Was Gone

Examples for the **Storage and databases** session of the Nibbo AWS series. They run against moto, a fake AWS on your laptop: no AWS account, no cost. Setup is in the [AWS examples README](../README.md#how-to-run).

## ex1_versioning_restore.py

A cleanup script deletes a cook's photos. With versioning on, a delete only adds a marker on top; removing the markers brings every photo back.

```bash
cd tutorials/aws/02-storage
python ex1_versioning_restore.py
```

What you should see:

```text
Photos uploaded: ['cooks/sunita/dal-makhani.jpg', 'cooks/sunita/paneer-tikka.jpg']
After the cleanup script: 0 photos visible
Hidden underneath: 3 versions, 2 delete markers
Restored: cooks/sunita/dal-makhani.jpg     -> 'dal photo'
Restored: cooks/sunita/paneer-tikka.jpg    -> 'photo v2, better light'
```

## ex2_presigned_link.py

The bucket stays private (Block Public Access), yet one photo can be shared for 10 minutes with a signed link.

```bash
cd tutorials/aws/02-storage
python ex2_presigned_link.py
```

What you should see:

```text
Block Public Access on all 4 settings: True
Link host:    tiffintrack-menu-photos.s3.amazonaws.com
Link path:    /cooks/sunita/paneer-tikka.jpg
Valid for:    600 seconds
Signed with:  AWS4-HMAC-SHA256 (change one letter and S3 refuses it)
```

## ex3_dynamodb_orders.py

DynamoDB keyed by customer and order id: one Query gets a customer's orders for today, and a conditional write refuses to overwrite an order.

```bash
cd tutorials/aws/02-storage
python ex3_dynamodb_orders.py
```

What you should see:

```text
Anil's orders today:
  2026-12-25#004  dal makhani  Rs 150
  2026-12-25#009  chole        Rs 120
Second write of order #004 refused: ConditionalCheckFailedException
Order #004 is still: dal makhani
```
