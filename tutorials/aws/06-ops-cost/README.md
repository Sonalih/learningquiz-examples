# Session 6, The 3 a.m. Bill

Examples for the **Operations, resilience and cost** session of the Nibbo AWS series. They run against moto, a fake AWS on your laptop: no AWS account, no cost. Setup is in the [AWS examples README](../README.md#how-to-run).

## ex1_error_alarm.py

A CloudWatch alarm: more than 5 server errors a minute for 3 minutes in a row. A bad deploy at 21:04 sets it off at 21:06. Example data.

```bash
cd tutorials/aws/06-ops-cost
python ex1_error_alarm.py
```

What you should see:

```text
21:00  5xx=  0                         OK
21:01  5xx=  1  #                      OK
21:02  5xx=  0                         OK
21:03  5xx=  2  ##                     OK
21:04  5xx=  9  #########              OK
21:05  5xx= 14  ##############         OK
21:06  5xx= 22  ###################### ALARM
Alarm 'orders-5xx-high' is ALARM: page the on-call person via SNS
```

## ex2_cost_by_tag.py

A month's costs grouped by the team tag, and the resources to delete: untagged, or servers almost never busy. Reads the example file monthly_costs_example.csv.

```bash
cd tutorials/aws/06-ops-cost
python ex2_cost_by_tag.py
```

What you should see:

```text
Month total: $537.55
  orders          $  374.50  69.7%
  (no team tag)   $  140.10  26.1%
  delivery        $   14.20   2.6%
  menu            $    8.75   1.6%
Suspects (no owner tag, or a server almost never busy):
  test-db-priya          RDS          $  96.30  (no team tag, CPU 0.4%)
  nat-gateway-old-vpc    NAT Gateway  $  43.80  (no team tag)
  demo-server-diwali     EC2          $  61.30  (CPU 1.1%)
Delete or stop these and the bill drops by $201.40 (37%)
```
