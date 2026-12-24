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

Tutorial: **Security of AI Systems** in the Cybersecurity tutorial on [learningquiz.in](https://learningquiz.in).
