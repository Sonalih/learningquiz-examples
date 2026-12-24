"""Ep 6, the AI bill: why Amara gasps, and three ways to bring it down.

PRICES ARE MADE-UP EXAMPLES. Check your own provider's price list.

Run: python 03_the_ai_bill.py
"""

PRICE = {  # dollars per 1 million tokens: (input, output)
    "big model": (3.00, 15.00),
    "small model": (0.25, 1.25),
}
REQUESTS_PER_MONTH = 120_000
IN_TOKENS, OUT_TOKENS = 3_000, 400   # the policy pages are sent every time
EASY_SHARE = 0.70                     # 70% of questions are simple
CACHE_DISCOUNT = 0.90                 # cached input is 90% cheaper
CACHED_SHARE = 0.80                   # the repeated policy pages


def cost(model, in_t, out_t, n):
    pi, po = PRICE[model]
    return n * (in_t * pi + out_t * po) / 1_000_000


plans = []
plans.append(("1. Big model for everything", cost("big model", IN_TOKENS, OUT_TOKENS, REQUESTS_PER_MONTH)))

cached_in = IN_TOKENS * (1 - CACHED_SHARE) + IN_TOKENS * CACHED_SHARE * (1 - CACHE_DISCOUNT)
plans.append(("2. + cache the policy pages", cost("big model", cached_in, OUT_TOKENS, REQUESTS_PER_MONTH)))

easy = int(REQUESTS_PER_MONTH * EASY_SHARE)
hard = REQUESTS_PER_MONTH - easy
plans.append(("3. + small model for easy questions",
              cost("small model", cached_in, OUT_TOKENS, easy) + cost("big model", cached_in, OUT_TOKENS, hard)))

print(f"{REQUESTS_PER_MONTH:,} requests a month\n")
base = plans[0][1]
for name, c in plans:
    print(f"{name:<38} ${c:>8,.2f}   ({c / base:.0%} of the first bill)")
