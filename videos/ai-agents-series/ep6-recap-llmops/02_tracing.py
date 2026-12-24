"""Ep 6, tracing: a log of every step Nibbo takes, with time and tokens.

When something goes wrong at 3 a.m., the trace shows exactly where.
The durations and token counts here are fixed example numbers.

Run: python 02_tracing.py
"""

TRACE = [
    # (depth, step, milliseconds, tokens, note)
    (0, "request: 'My wrap arrived squashed'", 2310, 0, "from: sam.lee@example.com"),
    (1, "guard: check for hidden text", 4, 0, "clean"),
    (1, "model: decide next step", 620, 410, "plan: look up policy"),
    (1, "tool: search_policies", 35, 0, "top card: Refunds (0.41)"),
    (1, "model: write reply", 1240, 520, "cites: Refunds"),
    (1, "tool: refund_one_order #212", 300, 0, "approved: under the limit"),
    (1, "guard: check reply for customer data", 3, 0, "no personal data"),
    (0, "done", 0, 0, "reply sent"),
]

print("TRACE  request 7f3a")
for depth, step, ms, tokens, note in TRACE:
    pad = "  " * depth + ("└─ " if depth else "")
    extra = f"{ms:>5} ms" + (f"  {tokens:>4} tokens" if tokens else "")
    print(f"{pad}{step:<40}{extra:<22} {note}")
total_ms = TRACE[0][2]
model_ms = sum(ms for _, s, ms, _, _ in TRACE if s.startswith("model"))
print(f"\nTotal {total_ms} ms, of which the model took {model_ms} ms ({model_ms / total_ms:.0%}).")
print(f"Tokens used: {sum(t for *_, t, _ in TRACE)}")
