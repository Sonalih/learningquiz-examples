"""Ep 1, scene "Check today's orders": a chatbot guesses, an agent uses a tool.

Run: python 01_chatbot_vs_agent.py   (no API key needed)
"""

ORDERS = [  # the real orders database for 24 December
    {"id": 101, "office": "Old Street", "meal": "falafel wrap"},
    {"id": 102, "office": "Old Street", "meal": "chicken salad"},
    {"id": 103, "office": "Liverpool Street", "meal": "vegan curry"},
]


def chatbot(question):
    """A chatbot only predicts likely-sounding text. It has no way to look."""
    return "You have 42 sandwiches and one very large cake today!"


def get_orders():
    """A tool: reads the real orders."""
    return ORDERS


def agent(question):
    """An agent has a goal and tools. It acts, then answers from what it saw."""
    orders = get_orders()                      # act: use the tool
    meals = ", ".join(o["meal"] for o in orders)
    return f"{len(orders)} orders today: {meals}."  # answer from the result


q = "Nibbo, check today's orders."
print("Chatbot:", chatbot(q))
print("Agent:  ", agent(q))
