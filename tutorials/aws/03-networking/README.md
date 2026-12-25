# Session 3, The App Nobody Could Reach

Examples for the **Networking** session of the Nibbo AWS series. They run against moto, a fake AWS on your laptop: no AWS account, no cost. Setup is in the [AWS examples README](../README.md#how-to-run).

## ex1_subnet_planner.py

Plan a VPC's addresses: a public and a private subnet in each of 2 Availability Zones, and a check that the range doesn't clash with the office network.

```bash
cd tutorials/aws/03-networking
python ex1_subnet_planner.py
```

What you should see:

```text
VPC 10.20.0.0/16: 65,536 addresses
subnet                 zone         range            usable
public-1a              ap-south-1a  10.20.0.0/20       4091
public-1b              ap-south-1b  10.20.16.0/20      4091
private-1a             ap-south-1a  10.20.32.0/20      4091
private-1b             ap-south-1b  10.20.48.0/20      4091
Spare /20 blocks for later (databases, a third zone...): 12
Overlaps the office network 10.20.8.0/24? True -> pick another range before peering or VPN
```

## ex2_route_check.py

Launch day: the app servers sit in a private subnet with no route out. The checker finds it; a NAT gateway and one route fix it.

```bash
cd tutorials/aws/03-networking
python ex2_route_check.py
```

What you should see:

```text
Launch day: where can each subnet send internet traffic?
  public     -> internet gateway
  private    -> NO WAY OUT
The app servers live in 'private', so they cannot call the payment provider.
After adding a NAT gateway and a route to it:
  public     -> internet gateway
  private    -> NAT gateway
Private servers can now call out; nobody outside can call in.
```
