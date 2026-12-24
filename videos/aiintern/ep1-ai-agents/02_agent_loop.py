"""Ep 1, the agent loop: THINK -> ACT -> OBSERVE, repeated until the goal is done.

The "model" here is a tiny practice brain written as rules, so it runs offline.
A real agent asks a language model to choose the next step; the loop is the same.

Run: python 02_agent_loop.py
"""

ORDERS = [
    {"id": 101, "meal": "falafel wrap", "vegan": True, "due": "11:30"},
    {"id": 102, "meal": "chicken salad", "vegan": False, "due": "12:15"},
    {"id": 103, "meal": "vegan curry", "vegan": True, "due": "12:45"},
    {"id": 104, "meal": "lentil soup", "vegan": True, "due": "11:50"},
]

TOOLS = {
    "get_orders": lambda state: ORDERS,
    "keep_vegan": lambda state: [o for o in state["last"] if o["vegan"]],
    "before_noon": lambda state: [o for o in state["last"] if o["due"] < "12:00"],
}


def practice_brain(goal, state):
    """Decides the next step from what it has seen so far."""
    seen = state["steps"]
    if "get_orders" not in seen:
        return "I need the orders first.", "get_orders"
    if "keep_vegan" not in seen:
        return "Now keep only the vegan ones.", "keep_vegan"
    if "before_noon" not in seen:
        return "Now keep the ones due before noon.", "before_noon"
    return f"Done. {len(state['last'])} vegan lunches are due before noon.", None


goal = "How many vegan lunches are due before noon?"
state = {"steps": [], "last": None}
print("GOAL:", goal)
for turn in range(1, 10):
    thought, action = practice_brain(goal, state)
    print(f"\nTurn {turn}\n  THINK:   {thought}")
    if action is None:
        break
    state["last"] = TOOLS[action](state)
    state["steps"].append(action)
    print(f"  ACT:     {action}()")
    print(f"  OBSERVE: {[o['meal'] for o in state['last']]}")
