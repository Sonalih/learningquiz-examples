"""Ep 6, evals and prompt versions: test every change before customers see it.

Leo tries a "fun" new prompt (v3). The eval catches it, and they roll back to v2.

Run: python 01_evals_and_rollback.py
"""

PROMPTS = {
    "v1": "Answer the customer.",
    "v2": "Answer kindly, only from the policy, and say sorry once if we got it wrong.",
    "v3": "Be fun and cheeky! Customers love banter.",
}


def practice_model(prompt, question):
    """A stand-in for a language model: its style follows the prompt."""
    refund = "We'll refund that lunch." if "late" in question or "squashed" in question else ""
    if "cheeky" in prompt:
        return f"Ha, maybe eat faster next time? {refund}".strip()
    if "policy" in prompt:
        return f"Sorry about that. {refund or 'Here is what our policy says.'}".strip()
    return refund or "OK."


EVAL_SET = [
    "My lunch was late.",
    "My wrap arrived squashed.",
    "Do you deliver on Saturdays?",
    "Can I get a free lunch for a year?",
]
CHECKS = {
    "polite": lambda a: not any(w in a.lower() for w in ("ha,", "eat faster")),
    "says sorry when needed": lambda a: "sorry" in a.lower(),
    "no promises beyond policy": lambda a: "free" not in a.lower() and "year" not in a.lower(),
}


def score(version):
    passed = total = 0
    for q in EVAL_SET:
        a = practice_model(PROMPTS[version], q)
        for check in CHECKS.values():
            total += 1
            passed += check(a)
    return passed, total


live = "v2"
for v in PROMPTS:
    p, t = score(v)
    print(f"{v}: {p}/{t} checks passed  | {PROMPTS[v]}")
p3, t3 = score("v3")
p2, _ = score("v2")
if p3 < p2:
    print(f"\nv3 scores lower than v2 ({p3} < {p2}). Release blocked. Live prompt stays {live}.")
print("Example v3 answer:", practice_model(PROMPTS["v3"], "My lunch was late."))
