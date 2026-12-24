"""Ep 1, a team of agents: a lead (orchestrator) routes each job to a specialist.

Run: python 05_team_of_agents.py
"""


def support_agent(msg):
    return "Replied kindly and logged the complaint."


def orders_agent(msg):
    return "Moved order 102 to 12:30."


def marketing_agent(msg):
    return "Drafted the weekly newsletter (not sent)."


TEAM = {
    "support": (support_agent, ["complaint", "refund", "late", "cold"]),
    "orders": (orders_agent, ["order", "delivery", "time", "move"]),
    "marketing": (marketing_agent, ["newsletter", "offer", "post"]),
}


def lead_nibbo(msg):
    """The orchestrator: reads the job, picks a specialist, passes it on."""
    words = msg.lower()
    for name, (agent, keywords) in TEAM.items():
        if any(k in words for k in keywords):
            return name, agent(msg)
    return "human", "Not sure. Asking Amara."


jobs = [
    "Customer says the soup was cold.",
    "Please move order 102 to 12:30.",
    "Write this week's newsletter.",
    "Can we open a shop in Paris?",
]
for job in jobs:
    who, result = lead_nibbo(job)
    print(f"{job:<36} -> {who:<9} | {result}")
