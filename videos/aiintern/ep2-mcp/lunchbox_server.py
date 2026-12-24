"""Ep 2, a real MCP server for Lunchbox London.

It gives an AI three kinds of "hands":
  tools      - actions it can call (read orders, book a meeting, send an email)
  resources  - documents it can read (the refund policy)
  prompts    - ready-made instructions (a polite reply template)

You don't run this file yourself: the client scripts start it for you.
Requires: pip install "mcp>=2,<3"
"""
from mcp.server import MCPServer

app = MCPServer("lunchbox-london")

ORDERS = {
    "2026-12-24": [
        {"id": 101, "office": "Old Street", "meal": "falafel wrap"},
        {"id": 102, "office": "Old Street", "meal": "chicken salad"},
        {"id": 103, "office": "Liverpool Street", "meal": "vegan curry"},
    ]
}
CALENDAR = []
OUTBOX = []


@app.tool()
def get_orders(day: str) -> list[dict]:
    """READ. List the lunch orders for a day (YYYY-MM-DD)."""
    return ORDERS.get(day, [])


@app.tool()
def book_meeting(title: str, when: str) -> str:
    """WRITE. Add a meeting to the team calendar."""
    CALENDAR.append({"title": title, "when": when})
    return f"Booked '{title}' at {when}."


@app.tool()
def send_email(to: str, subject: str) -> str:
    """WRITE, RISKY. Send an email to a customer, or to 'ALL' customers."""
    OUTBOX.append({"to": to, "subject": subject})
    return f"Email sent to {to}: {subject}"


@app.resource("policy://refunds")
def refund_policy() -> str:
    """The real refund policy."""
    return "Refund the price of one lunch if it arrives late or damaged. No other compensation."


@app.prompt()
def polite_reply(customer: str, problem: str) -> str:
    """A template for kind, short replies."""
    return f"Write a short, kind reply to {customer} about: {problem}. Say sorry once."


if __name__ == "__main__":
    app.run()  # talks to the client over stdin/stdout
