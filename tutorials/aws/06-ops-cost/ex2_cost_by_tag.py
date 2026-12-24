"""Session 6, The 3 a.m. Bill: who spent what, and what is nobody using?

Reads a small EXAMPLE cost export (monthly_costs_example.csv). In real AWS this
comes from Cost Explorer or the Cost and Usage Report, grouped by a 'team' tag.
"""
import csv
from collections import defaultdict
from pathlib import Path

rows = list(csv.DictReader(open(Path(__file__).with_name("monthly_costs_example.csv"), encoding="utf-8")))
total = sum(float(r["monthly_usd"]) for r in rows)

by_team = defaultdict(float)
for r in rows:
    by_team[r["team"] or "(no team tag)"] += float(r["monthly_usd"])
print(f"Month total: ${total:,.2f}")
for team, usd in sorted(by_team.items(), key=lambda kv: -kv[1]):
    print(f"  {team:15} ${usd:8.2f}  {usd / total:5.1%}")

print("Suspects (no owner tag, or a server almost never busy):")
waste = 0.0
for r in rows:
    reasons = []
    if not r["team"]:
        reasons.append("no team tag")
    if r["avg_cpu_percent"] and float(r["avg_cpu_percent"]) < 2:
        reasons.append(f"CPU {r['avg_cpu_percent']}%")
    if reasons:
        waste += float(r["monthly_usd"])
        print(f"  {r['resource']:22} {r['service']:12} ${float(r['monthly_usd']):7.2f}  ({', '.join(reasons)})")
print(f"Delete or stop these and the bill drops by ${waste:.2f} ({waste / total:.0%})")
