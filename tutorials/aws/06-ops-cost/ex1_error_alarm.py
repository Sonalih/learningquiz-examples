"""Session 6: a CloudWatch alarm on server errors (5xx) from the load balancer."""
from datetime import datetime, timedelta, timezone

import _path  # noqa: F401
from fake_aws import REGION

import boto3
from moto import mock_aws

THRESHOLD = 5  # more than 5 errors a minute...
PERIODS = 3    # ...for 3 minutes in a row
IST = timezone(timedelta(hours=5, minutes=30))


@mock_aws
def main():
    cw = boto3.client("cloudwatch", region_name=REGION)
    cw.put_metric_alarm(
        AlarmName="orders-5xx-high", Namespace="TiffinTrack", MetricName="HTTP_5XX", Statistic="Sum",
        Period=60, EvaluationPeriods=PERIODS, Threshold=THRESHOLD, ComparisonOperator="GreaterThanThreshold",
        AlarmActions=["arn:aws:sns:ap-south-1:111122223333:oncall"])

    start = datetime(2026, 12, 24, 21, 0, tzinfo=IST)
    errors = [0, 1, 0, 2, 9, 14, 22, 3]  # errors per minute (example data): a bad deploy at 21:04
    for minute, count in enumerate(errors):
        cw.put_metric_data(Namespace="TiffinTrack", MetricData=[{
            "MetricName": "HTTP_5XX", "Timestamp": start + timedelta(minutes=minute), "Value": count}])

    stats = cw.get_metric_statistics(Namespace="TiffinTrack", MetricName="HTTP_5XX", Period=60,
                                     StartTime=start, EndTime=start + timedelta(minutes=len(errors)),
                                     Statistics=["Sum"])["Datapoints"]
    points = sorted((p["Timestamp"], p["Sum"]) for p in stats)
    run = 0
    for ts, total in points:
        run = run + 1 if total > THRESHOLD else 0
        state = "ALARM" if run >= PERIODS else "OK"
        print(f"{ts.astimezone(IST):%H:%M}  5xx={int(total):3}  {'#' * int(total):22} {state}")
        if state == "ALARM":
            cw.set_alarm_state(AlarmName="orders-5xx-high", StateValue="ALARM",
                               StateReason=f"{PERIODS} minutes above {THRESHOLD} errors")
            break
    alarm = cw.describe_alarms(AlarmNames=["orders-5xx-high"])["MetricAlarms"][0]
    print(f"Alarm '{alarm['AlarmName']}' is {alarm['StateValue']}: page the on-call person via SNS")


if __name__ == "__main__":
    main()
