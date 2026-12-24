"""Ep 1, planning: break a big goal into small steps, then do them one by one.

Run: python 04_plan_then_act.py
"""

goal = "Prepare lunch for Friday's investor meeting for 8 people, 2 of them vegan."


def make_plan(goal):
    return [
        ("check_calendar", "Find the meeting time"),
        ("count_people", "Work out meals: vegan and regular"),
        ("check_stock", "Check we have the ingredients"),
        ("draft_order", "Draft the kitchen order"),
        ("ask_human", "Ask Amara to approve before ordering"),
    ]


def do(step):
    results = {
        "check_calendar": "Friday 1:00 pm, Room 2",
        "count_people": "6 regular + 2 vegan",
        "check_stock": "Short on falafel: need 2 more portions",
        "draft_order": "8 lunches + 2 extra falafel portions, deliver 12:40",
        "ask_human": "Waiting for Amara's approval",
    }
    return results[step]


print("GOAL:", goal)
plan = make_plan(goal)
print("\nPLAN:")
for i, (_, desc) in enumerate(plan, 1):
    print(f"  {i}. {desc}")
print("\nDOING IT:")
for i, (step, _) in enumerate(plan, 1):
    print(f"  {i}. {step:<15} -> {do(step)}")
