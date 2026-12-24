# Episode 6: Recap, Everything About AI Agents in One Hour

Nibbo's whole journey, plus how to run an AI system every day (LLMOps).

| File | What it shows |
|---|---|
| `01_evals_and_rollback.py` | Prompt v1 8/12, v2 12/12, v3 ("be cheeky") 4/12, so v3 is blocked and v2 stays live |
| `02_tracing.py` | A trace of one request: every step, its time and tokens; the model takes 81% of the time |
| `03_the_ai_bill.py` | $1,800 a month, then $1,022 with caching, then $366 with a small model for easy questions (made-up example prices) |
| `04_the_whole_nibbo.py` | Tools, the policy library and the guards together, with a log |

`04_the_whole_nibbo.py` reuses code from `ep3-rag` and `ep5-prompt-injection`, so keep the folders together.

## How to run

First time? Follow the setup steps in the [main README](../../../README.md#how-to-run-the-examples) (Python 3.10+, download, virtual environment). No installs needed. Keep the `ep3-rag` and `ep5-prompt-injection` folders next to this one: `04_the_whole_nibbo.py` uses their code.

From the top folder of the repo:

```bash
cd videos/ai-agents-series/ep6-recap-llmops
python 01_evals_and_rollback.py
python 02_tracing.py
python 03_the_ai_bill.py
python 04_the_whole_nibbo.py
```

(On macOS and Linux use `python3` if `python` is not found.) No API key or account is needed.

Or run all of them and check they pass: `python run_all.py ep6` from the top folder.

What you should see from `python 03_the_ai_bill.py`:

```
1. Big model for everything            $1,800.00   (100% of the first bill)
2. + cache the policy pages            $1,022.40   (57% of the first bill)
3. + small model for easy questions    $  366.36   (20% of the first bill)
```

Tutorials: **LLMOps**, **MCP**, **AI Coding Agents** and **Security of AI Systems** on [learningquiz.in](https://learningquiz.in).
