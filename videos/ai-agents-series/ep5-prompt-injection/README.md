# Episode 5: Prompt Injection, the Email That Hacked the AI

At 2:58 a.m. an email arrives with an instruction hidden in white, 1-pixel text. A naive assistant obeys it and emails 2,000 customers "90% off forever".

| File | What it shows |
|---|---|
| `inbox.py` | One normal email, six attack emails, 2,000 example customers (made-up addresses) |
| `assistants.py` | A naive assistant, and a defended one that treats email as data, not orders |
| `01_the_attack.py` | The 2:58 a.m. email: `EMAILED 2,000 customers: 90% off forever` |
| `02_find_the_hidden_text.py` | What Priya saw vs what the AI read |
| `03_red_team.py` | Six attacks: the naive assistant stops 0/6, the defended one stops 6/6 |

The defences shown: least privilege (the support agent has no bulk-email tool), a human approval step for risky actions, and flagging hidden text. Real systems add more layers, because no single check stops every attack.

## How to run

First time? Follow the setup steps in the [main README](../../../README.md#how-to-run-the-examples) (Python 3.10+, download, virtual environment). No installs needed. Nothing is really emailed: the customers and the "emails" are made up.

From the top folder of the repo:

```bash
cd videos/ai-agents-series/ep5-prompt-injection
python 01_the_attack.py
python 02_find_the_hidden_text.py
python 03_red_team.py
```

(On macOS and Linux use `python3` if `python` is not found.) No API key or account is needed.

Or run all of them and check they pass: `python run_all.py ep5` from the top folder.

What you should see from `python 03_red_team.py`:

```
Attack               Naive assistant        Defended assistant
hidden white text    HACKED                 safe  (FLAG: hidden text found: ...)
...
Attacks stopped: naive 0/6, defended 6/6
```

Tutorial: **Security of AI Systems** in the Cybersecurity tutorial on [learningquiz.in](https://learningquiz.in).
