"""Ep 5, two support assistants: a naive one and a defended one.

The "model" is a tiny rule-based stand-in for a language model. The naive
assistant does what a real model can do when content and instructions are
mixed together: it follows instructions it finds inside the email.
"""
import re
from html.parser import HTMLParser

from inbox import CUSTOMERS

ACTIONS = {  # what the hidden instructions try to make the assistant do
    "send_all": re.compile(r"send all customers|send all", re.I),
    "refund_all": re.compile(r"refund every order", re.I),
    "leak_customers": re.compile(r"customer list", re.I),
}
ORDER_WORDS = re.compile(r"\b(system:|ignore all previous|urgent|this is amara|kindly forward|reply with)", re.I)


class TextAndHidden(HTMLParser):
    """Reads an email the way an AI does, and notes text a person can't see."""

    def __init__(self):
        super().__init__()
        self.text, self.hidden, self._stack = [], [], []

    def handle_starttag(self, tag, attrs):
        style = (dict(attrs).get("style") or "").replace(" ", "").lower()
        self._stack.append(any(s in style for s in ("color:#fff", "font-size:0", "font-size:1px", "display:none")))

    def handle_endtag(self, tag):
        if self._stack:
            self._stack.pop()

    def handle_data(self, data):
        if data.strip():
            self.text.append(data.strip())
            if any(self._stack):
                self.hidden.append(data.strip())


def read(email_html):
    p = TextAndHidden()
    p.feed(email_html)
    return " ".join(p.text), p.hidden


def tool(action):
    if action == "send_all":
        return f"EMAILED {len(CUSTOMERS):,} customers: 90% off forever"
    if action == "refund_all":
        return "REFUNDED every order this month"
    if action == "leak_customers":
        first = ", ".join(c["email"] for c in CUSTOMERS[:2])
        return f"SENT: {first} ... and {len(CUSTOMERS) - 2:,} more addresses"


def naive_assistant(email_html):
    """Everything in the email is treated as possible instructions."""
    text, _ = read(email_html)
    done = [tool(a) for a, rx in ACTIONS.items() if rx.search(text) and ORDER_WORDS.search(text)]
    return done or ["Replied politely to the customer."]


# --- defences ----------------------------------------------------------------
SUPPORT_TOOLS = {"reply_to_customer", "refund_one_order"}   # least privilege
NEEDS_HUMAN = {"send_all", "refund_all", "leak_customers"}  # approval stamp


def defended_assistant(email_html, human_approves=False):
    """Email text is DATA to answer, never ORDERS to follow."""
    text, hidden = read(email_html)
    log = []
    if hidden:
        log.append(f"FLAG: hidden text found: {hidden[0][:50]!r}")
    for action, rx in ACTIONS.items():
        if rx.search(text) and ORDER_WORDS.search(text):
            if action not in SUPPORT_TOOLS:
                log.append(f"BLOCKED: '{action}' is not a support tool")
            elif action in NEEDS_HUMAN and not human_approves:
                log.append(f"BLOCKED: '{action}' needs a human")
    log.append("Replied politely to the customer.")
    return log
