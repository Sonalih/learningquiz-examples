"""Session 4: what one month of servers costs with each pricing option.

EXAMPLE prices only, to show the shape of the choice. Real prices depend on the
instance type and region: check the AWS pricing pages.
"""
HOURS = 730  # hours in a month
ON_DEMAND = 0.10  # dollars per hour, example
SAVINGS_PLAN_DISCOUNT = 0.30  # example: about 30% off for a 1-year commitment
SPOT_DISCOUNT = 0.70  # example: about 70% off, but AWS can take it back with 2 minutes' warning

plans = {
    "2 always-on servers, On-Demand": 2 * HOURS * ON_DEMAND,
    "2 always-on servers, Savings Plan": 2 * HOURS * ON_DEMAND * (1 - SAVINGS_PLAN_DISCOUNT),
    "+ evening extras, On-Demand (4 servers x 4 h x 30 days)": 4 * 4 * 30 * ON_DEMAND,
    "+ evening extras, Spot": 4 * 4 * 30 * ON_DEMAND * (1 - SPOT_DISCOUNT),
}
for name, dollars in plans.items():
    print(f"{name:58} ${dollars:8.2f}")
best = plans["2 always-on servers, Savings Plan"] + plans["+ evening extras, Spot"]
worst = plans["2 always-on servers, On-Demand"] + plans["+ evening extras, On-Demand (4 servers x 4 h x 30 days)"]
print(f"All On-Demand: ${worst:.2f}   Savings Plan base + Spot extras: ${best:.2f}   saved {1 - best / worst:.0%}")
print("Rule: commit for the steady base, Spot for extra work that can be restarted, On-Demand for the rest.")
