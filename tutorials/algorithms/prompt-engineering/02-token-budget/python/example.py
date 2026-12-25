# Fitting a chat into the model's context window: keep the system prompt,
# then the newest messages that still fit the token budget.
# Tokens are estimated as 1 per 4 characters (a common rule of thumb for English;
# real code asks the model's own tokenizer).
import math

BUDGET = 60
SYSTEM = "You are Nibbo, TiffinTrack's helper. Be short and polite."
CHAT = [
    ("user", "Hi! I ordered paneer tikka and dal makhani for my office team at noon."),
    ("assistant", "Thanks! Your order 4417 is confirmed for 12:00."),
    ("user", "Can you add two more rotis?"),
    ("assistant", "Done. Two rotis added to order 4417."),
    ("user", "Where is my rider now?"),
]


def tokens(text):
    return math.ceil(len(text) / 4)


def fit(system, chat, budget):
    used, kept = tokens(system), []
    for role, text in reversed(chat):  # newest first
        cost = tokens(text)
        if used + cost > budget:
            break
        kept.insert(0, (role, text))
        used += cost
    return kept, used


kept, used = fit(SYSTEM, CHAT, BUDGET)
print(f"system prompt: {tokens(SYSTEM)} tokens, budget {BUDGET}")
for role, text in CHAT:
    mark = "keep" if (role, text) in kept else "drop"
    print(f"  {mark}  {tokens(text):2} tokens  {role:9} {text}")
print(f"sent: {used} tokens, {len(kept)} of {len(CHAT)} messages")
print("The oldest message is dropped first. Real apps often replace it with a short summary instead.")
