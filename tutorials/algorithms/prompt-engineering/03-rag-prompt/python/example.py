# A RAG prompt: find the most relevant handbook passages, then build a prompt
# that tells the model to answer ONLY from them, cite them, and say when it does not know.
import re

HANDBOOK = [
    "Refunds: an order more than 45 minutes late gets a full refund.",
    "Allergens: the pad thai contains peanuts; the falafel wrap contains sesame.",
    "Delivery hours: 11:30 to 14:30, Monday to Friday.",
    "Vegetarian dishes: falafel wrap, jacket potato and dal.",
]
STOP = {"the", "a", "an", "is", "are", "my", "do", "does", "in", "of", "to", "and", "i", "you", "what", "any"}


def words(text):
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP}


def retrieve(question, k=2):
    q = words(question)
    scored = sorted(((len(q & words(p)), i) for i, p in enumerate(HANDBOOK)), key=lambda t: (-t[0], t[1]))
    return [i for score, i in scored[:k] if score > 0]


def rag_prompt(question):
    hits = retrieve(question)
    sources = "\n".join(f"[{n}] {HANDBOOK[i]}" for n, i in enumerate(hits, 1)) or "(no matching passages)"
    return ("Answer the question using ONLY the sources below. Cite them like [1].\n"
            "If the sources do not contain the answer, reply exactly: I don't know.\n\n"
            f"Sources:\n{sources}\n\nQuestion: {question}\nAnswer:")


for question in ["Does the pad thai have peanuts?", "What is the wifi password?"]:
    print("=" * 60)
    print(rag_prompt(question))
