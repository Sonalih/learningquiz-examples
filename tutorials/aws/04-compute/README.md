# Session 4, The Diwali Rush

Examples for the **Compute, containers and serverless** session of the Nibbo AWS series. They run against moto, a fake AWS on your laptop: no AWS account, no cost. Setup is in the [AWS examples README](../README.md#how-to-run).

## ex1_lambda_handler.py

A Lambda function run on your laptop with the same event API Gateway would send it.

```bash
cd tutorials/aws/04-compute
python ex1_lambda_handler.py
```

What you should see:

```text
POST /orders {"dish": "paneer-tikka", "quantity": 2} -> 200 {"dish": "paneer-tikka", "quantity": 2, "totalRupees": 360}
POST /orders {"dish": "pizza"}                      -> 404 {"error": "pizza is not on the menu"}
POST /orders {}                                     -> 400 {"error": "send dish and quantity"}
```

## ex2_diwali_autoscaling.py

Diwali evening in 5-minute steps: one server drops orders from 6:10 p.m.; an Auto Scaling group aiming for 60% busy grows to 20 servers and back. Example numbers.

```bash
cd tutorials/aws/04-compute
python ex2_diwali_autoscaling.py
```

What you should see:

```text
time    orders/min     1 server   auto scaling  servers
6:00pm         300           OK             OK        2
6:05pm         400           OK             OK        2
6:10pm         500    drops 100             OK        2
6:15pm         700    drops 300             OK        3
6:20pm         900    drops 500             OK        3
6:25pm        1250    drops 850             OK        4
6:30pm        1600   drops 1200             OK        6
6:35pm        2100   drops 1700             OK        7
6:40pm        2600   drops 2200             OK        9
6:45pm        3200   drops 2800             OK       11
6:50pm        3800   drops 3400             OK       14
6:55pm        4200   drops 3800             OK       16
7:00pm        4600   drops 4200             OK       18
7:05pm        4700   drops 4300             OK       20
7:10pm        4800   drops 4400             OK       20
7:15pm        4600   drops 4200             OK       20
7:20pm        4400   drops 4000             OK       20
7:25pm        3800   drops 3400             OK       19
7:30pm        3200   drops 2800             OK       16
7:35pm        2500   drops 2100             OK       14
7:40pm        1800   drops 1400             OK       11
7:45pm        1350    drops 950             OK        8
7:50pm         900    drops 500             OK        6
7:55pm         700    drops 300             OK        4
8:00pm         500    drops 100             OK        3
Orders lost over the evening: 1 server 247,500, auto scaling 0
Peak: 4800 orders/min needs 12 servers at 100%, auto scaling ran up to 20 and back down to 3
```

## ex3_pricing_options.py

One month of servers with On-Demand, a Savings Plan and Spot. EXAMPLE prices, to show the shape of the choice; check the AWS pricing pages for real ones.

```bash
cd tutorials/aws/04-compute
python ex3_pricing_options.py
```

What you should see:

```text
2 always-on servers, On-Demand                             $  146.00
2 always-on servers, Savings Plan                          $  102.20
+ evening extras, On-Demand (4 servers x 4 h x 30 days)    $   48.00
+ evening extras, Spot                                     $   14.40
All On-Demand: $194.00   Savings Plan base + Spot extras: $116.60   saved 40%
Rule: commit for the steady base, Spot for extra work that can be restarted, On-Demand for the rest.
```
