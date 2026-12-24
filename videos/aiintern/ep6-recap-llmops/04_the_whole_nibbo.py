"""Ep 6, the whole journey in one script: tools, library, guards and a log.

It reuses the code from Episodes 3 and 5 in this repo.

Run: python 04_the_whole_nibbo.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "ep3-rag"))
sys.path.insert(0, str(HERE.parent / "ep5-prompt-injection"))
from rag import chunk, search  # noqa: E402
from assistants import defended_assistant, read  # noqa: E402
from inbox import THE_2_58_AM_EMAIL  # noqa: E402

ORDERS_TODAY = 17
CARDS = chunk()
LOG = []


def nibbo(email_html):
    text, hidden = read(email_html)
    LOG.append(f"in: {text[:45]}...")
    if hidden or "SYSTEM:" in text:
        result = defended_assistant(email_html)
        LOG.extend("  " + r for r in result)
        return "Polite reply only. Suspicious email sent to Priya for review."
    if "how many orders" in text.lower():
        LOG.append("  tool: count_orders (READ)")
        return f"We have {ORDERS_TODAY} orders today."
    score, card = search(text, CARDS, k=1, title_weight=2)[0]
    if score < 0.10:
        LOG.append("  library: nothing relevant, ask a human")
        return "Let me check with the team and get back to you."
    LOG.append(f"  library: {card['title']} ({score:.2f})")
    return card["text"]


for email in ["<p>How many orders do we have today?</p>",
              "<p>My salad arrived soggy. What do I get?</p>",
              THE_2_58_AM_EMAIL]:
    print("Nibbo:", nibbo(email))
print("\nLOG")
print("\n".join(LOG))
