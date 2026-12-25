# Prompt templates and few-shot examples: build the prompt with code, not by hand.
# A template keeps the instructions the same every time; examples show the model the exact answer format.

INSTRUCTIONS = "Sort the customer message into one label: REFUND, ALLERGEN, DELIVERY or OTHER.\nAnswer with the label only."
EXAMPLES = [
    ("My order came 1 hour late, I want my money back", "REFUND"),
    ("Does the falafel wrap have sesame?", "ALLERGEN"),
    ("Where is my rider?", "DELIVERY"),
]


def build_prompt(message, shots):
    parts = [INSTRUCTIONS, ""]
    for text, label in EXAMPLES[:shots]:
        parts += [f"Message: {text}", f"Label: {label}", ""]
    parts += [f"Message: {message.strip()}", "Label:"]
    return "\n".join(parts)


message = "  is there peanut in the pad thai??  "
for shots in (0, 3):
    prompt = build_prompt(message, shots)
    print(f"----- {shots}-shot prompt ({len(prompt)} characters) -----")
    print(prompt)
print("-----")
print("Few-shot costs more characters, but the model copies the format: one word, from our list.")
