# Session 5, The Orders That Arrived Twice

Examples for the **Messaging and events** session of the Nibbo AWS series. They run against moto, a fake AWS on your laptop: no AWS account, no cost. Setup is in the [AWS examples README](../README.md#how-to-run).

## ex1_order_arrives_twice.py

SQS can deliver a message twice. The naive kitchen charges the customer twice; the idempotent one records each order id with a conditional write and skips repeats.

```bash
cd tutorials/aws/05-messaging
python ex1_order_arrives_twice.py
```

What you should see:

```text
Naive kitchen:
  got N-1001 -> charge Rs 180
  got N-1001 -> charge Rs 180
  customer charged Rs 360
Idempotent kitchen:
  got I-1001 -> charge Rs 180
  got I-1001 again -> already done, skip
  customer charged Rs 180
```

## ex2_dead_letter_queue.py

An order nobody can read is tried 3 times, then SQS moves it to the dead-letter queue, so it can't block the others.

```bash
cd tutorials/aws/05-messaging
python ex2_dead_letter_queue.py
```

What you should see:

```text
kitchen: cooked 'order 2001: veg biryani'
kitchen: cannot read 'order 2002: ??? (corrupted)', leaving it (try again later)
kitchen: cooked 'order 2003: chole'
kitchen: cannot read 'order 2002: ??? (corrupted)', leaving it (try again later)
kitchen: cannot read 'order 2002: ??? (corrupted)', leaving it (try again later)
Dead-letter queue now holds: ['order 2002: ??? (corrupted)']
Main queue is empty: True
```
