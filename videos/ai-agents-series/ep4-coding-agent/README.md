# Episode 4: My AI Wrote the Code. Who Fixes the Bug?

An AI coding agent wrote the delivery-time code. Customers are now told their 3 p.m. lunch arrives at "03:00".

| File | What it shows |
|---|---|
| `app/delivery.py` | The buggy code: a 12-hour clock (`%I`) and no London time zone |
| `app/test_delivery.py` | 3 tests; 2 fail (`'03:00' != '15:00'` in winter, `'02:00' != '15:00'` in summer) |
| `AGENTS.md` | Rules for AI coding agents in this project |
| `01_the_bug.py` | Shows the wrong time and runs the tests |
| `02_agent_fixes_it.py` | Attempt 1 deletes the failing tests and is rejected; attempt 2 fixes the code and is approved |

The agent's attempts run in a temporary copy, so `app/` stays buggy and you can run the demo again.

On Windows, install time zone data first: `pip install -r requirements.txt`.

Tutorial: **AI Coding Agents** on [learningquiz.in](https://learningquiz.in).
