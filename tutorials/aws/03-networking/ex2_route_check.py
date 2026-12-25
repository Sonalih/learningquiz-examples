"""Session 3, The App Nobody Could Reach: find the subnet with no way out, then fix it."""
import _path  # noqa: F401
from fake_aws import REGION

import boto3
from moto import mock_aws


def way_out(ec2, subnet_id, vpc_id):
    """Which route does traffic to the internet (0.0.0.0/0) take from this subnet?"""
    tables = ec2.describe_route_tables(Filters=[{"Name": "association.subnet-id", "Values": [subnet_id]}])["RouteTables"]
    if not tables:  # no table of its own: the VPC's main route table applies
        tables = ec2.describe_route_tables(Filters=[{"Name": "vpc-id", "Values": [vpc_id]},
                                                    {"Name": "association.main", "Values": ["true"]}])["RouteTables"]
    for route in tables[0]["Routes"]:
        if route.get("DestinationCidrBlock") == "0.0.0.0/0":
            return route.get("GatewayId") or route.get("NatGatewayId")
    return None


def report(ec2, subnets, vpc_id):
    for name, sid in subnets.items():
        target = way_out(ec2, sid, vpc_id)
        kind = ("internet gateway" if target and target.startswith("igw") else
                "NAT gateway" if target and target.startswith("nat") else "NO WAY OUT")
        print(f"  {name:10} -> {kind}")


@mock_aws
def main():
    ec2 = boto3.client("ec2", region_name=REGION)
    vpc = ec2.create_vpc(CidrBlock="10.20.0.0/16")["Vpc"]["VpcId"]
    public = ec2.create_subnet(VpcId=vpc, CidrBlock="10.20.0.0/20", AvailabilityZone="ap-south-1a")["Subnet"]["SubnetId"]
    private = ec2.create_subnet(VpcId=vpc, CidrBlock="10.20.32.0/20", AvailabilityZone="ap-south-1a")["Subnet"]["SubnetId"]

    igw = ec2.create_internet_gateway()["InternetGateway"]["InternetGatewayId"]
    ec2.attach_internet_gateway(InternetGatewayId=igw, VpcId=vpc)
    public_rt = ec2.create_route_table(VpcId=vpc)["RouteTable"]["RouteTableId"]
    ec2.create_route(RouteTableId=public_rt, DestinationCidrBlock="0.0.0.0/0", GatewayId=igw)
    ec2.associate_route_table(RouteTableId=public_rt, SubnetId=public)

    subnets = {"public": public, "private": private}
    print("Launch day: where can each subnet send internet traffic?")
    report(ec2, subnets, vpc)
    print("The app servers live in 'private', so they cannot call the payment provider.")

    # The fix: a NAT gateway in the public subnet, and a route to it from the private subnet
    eip = ec2.allocate_address(Domain="vpc")["AllocationId"]
    nat = ec2.create_nat_gateway(SubnetId=public, AllocationId=eip)["NatGateway"]["NatGatewayId"]
    private_rt = ec2.create_route_table(VpcId=vpc)["RouteTable"]["RouteTableId"]
    ec2.create_route(RouteTableId=private_rt, DestinationCidrBlock="0.0.0.0/0", NatGatewayId=nat)
    ec2.associate_route_table(RouteTableId=private_rt, SubnetId=private)

    print("After adding a NAT gateway and a route to it:")
    report(ec2, subnets, vpc)
    print("Private servers can now call out; nobody outside can call in.")


if __name__ == "__main__":
    main()
