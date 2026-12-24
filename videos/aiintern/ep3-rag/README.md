# Episode 3: The Chatbot That Lied (RAG)

The support bot promises a free lunch for a year. The team fixes it with retrieval-augmented generation (RAG): fetch the right policy first, then answer from it.

| File | What it shows |
|---|---|
| `policies.txt` | The policy book: 6 short sections |
| `rag.py` | A small RAG toolkit: cut into cards, turn text into vectors, find the nearest cards |
| `01_the_lie.py` | The bot with no documents makes up a generous answer |
| `02_cards_and_stars.py` | Exact-word search finds nothing for "soggy" (0.00); meaning search finds Refunds (0.41) |
| `03_answer_with_source.py` | Answers quote the policy and name the source; unknown questions go to a human |
| `04_eval.py` | The exam: 7/9 with exact words, 8/9 with meaning, 9/9 with titles weighted |

`rag.py` counts words and uses a small hand-written list of similar words, so it runs anywhere with no downloads. A real system uses a neural embedding model and a vector database, but the steps are the same.

## How to run

First time? Follow the setup steps in the [main README](../../../README.md#how-to-run-the-examples) (Python 3.10+, download, virtual environment). No installs needed.

From the top folder of the repo:

```bash
cd videos/aiintern/ep3-rag
python 01_the_lie.py
python 02_cards_and_stars.py
python 03_answer_with_source.py
python 04_eval.py
```

(On macOS and Linux use `python3` if `python` is not found.) No API key or account is needed.

Or run all of them and check they pass: `python run_all.py ep3` from the top folder.

What you should see from `python 04_eval.py`:

```
Exact words          7/9 correct
...
Meaning              8/9 correct
...
Meaning + titles x2  9/9 correct
```

Tutorial: **LLMOps** on [learningquiz.in](https://learningquiz.in).
