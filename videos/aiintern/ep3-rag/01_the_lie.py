"""Ep 3, the lie: without the policy, the bot makes up a generous answer.

Run: python 01_the_lie.py
"""

question = "My salad arrived soggy. What do I get?"


def bot_without_documents(q):
    # A language model with no facts still answers confidently.
    # It produces text that *sounds* like customer service.
    return "So sorry! You'll get a full refund plus free lunch for a year!"


print("Customer:", question)
print("Bot:     ", bot_without_documents(question))
print("\nPriya: 'We don't offer that. Nobody does.'")
