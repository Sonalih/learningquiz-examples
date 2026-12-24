# Episode 3: RAG in One Hour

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

Tutorial: **LLMOps** on [learningquiz.in](https://learningquiz.in).
