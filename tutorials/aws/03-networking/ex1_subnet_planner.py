"""Session 3: plan a VPC's addresses: 2 Availability Zones, a public and a private subnet in each."""
import ipaddress

VPC = ipaddress.ip_network("10.20.0.0/16")
ZONES = ["ap-south-1a", "ap-south-1b"]

# Cut the /16 into /20 blocks of 4,096 addresses each and hand them out in order
blocks = VPC.subnets(new_prefix=20)
print(f"VPC {VPC}: {VPC.num_addresses:,} addresses")
print(f"{'subnet':22} {'zone':12} {'range':16} {'usable':>6}")
for tier in ["public", "private"]:
    for zone in ZONES:
        net = next(blocks)
        usable = net.num_addresses - 5  # AWS keeps 5 addresses in every subnet
        print(f"{tier + '-' + zone[-2:]:22} {zone:12} {str(net):16} {usable:>6}")
left = sum(1 for _ in blocks)
print(f"Spare /20 blocks for later (databases, a third zone...): {left}")

# A quick check that catches a common mistake: overlapping with the office network
office = ipaddress.ip_network("10.20.8.0/24")
print(f"Overlaps the office network {office}? {VPC.overlaps(office)} -> pick another range before peering or VPN")
