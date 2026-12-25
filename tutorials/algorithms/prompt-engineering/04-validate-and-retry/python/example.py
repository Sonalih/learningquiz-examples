# Never trust a model's output blindly: pull out the JSON, check it, and retry with the error.
# The "model" here is a stand-in that answers badly first, then correctly,
# so the example runs with no API key. The checking code is what you would use for real.
import json

REPLIES = iter([
    'Sure! Here is the order: {"item": "pad thai", "quantity": "two"}',
    'Sorry about that. {"item": "pad thai", "quantity": 2, "notes": "no peanuts"}',
])


def fake_model(prompt):
    return next(REPLIES)


def extract_json(reply):
    start, end = reply.find("{"), reply.rfind("}")
    if start < 0 or end < start:
        raise ValueError("no JSON object in the reply")
    return json.loads(reply[start:end + 1])


def check(order):
    problems = []
    if not isinstance(order.get("item"), str) or not order["item"]:
        problems.append("item must be a non-empty string")
    if not isinstance(order.get("quantity"), int) or not 1 <= order["quantity"] <= 20:
        problems.append("quantity must be a whole number from 1 to 20")
    return problems


prompt = 'Turn this into JSON with keys item, quantity, notes: "two pad thai please, no peanuts"'
for attempt in range(1, 4):
    reply = fake_model(prompt)
    print(f"attempt {attempt} reply: {reply}")
    try:
        order = extract_json(reply)
        problems = check(order)
    except ValueError as e:
        problems = [str(e)]
    if not problems:
        print(f"valid order: item={order['item']}, quantity={order['quantity']}, notes={order.get('notes', '')}")
        break
    print("  rejected:", "; ".join(problems))
    prompt += "\nYour last answer was wrong: " + "; ".join(problems) + ". Reply with the JSON only."
else:
    print("gave up after 3 attempts: show the customer a form instead")
