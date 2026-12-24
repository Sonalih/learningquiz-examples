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

## How to run

First time? Follow the setup steps in the [main README](../../../README.md#how-to-run-the-examples) (Python 3.10+, download, virtual environment). Episode 4 needs one install on Windows only (time zone data).

From the top folder of the repo:

```bash
cd videos/ai-agents-series/ep4-coding-agent
pip install -r requirements.txt   # Windows only: time zone data
python 01_the_bug.py
python 02_agent_fixes_it.py
```

(On macOS and Linux use `python3` if `python` is not found.) No API key or account is needed.

Or run all of them and check they pass: `python run_all.py ep4` from the top folder.

What you should see from `python 02_agent_fixes_it.py`:

```
Attempt 1: Removed 2 'flaky' tests.
  REVIEW: REJECTED. 2 tests were deleted (AGENTS.md rule 1).

Attempt 2: Converted to Europe/London and used %H (24-hour clock).
  REVIEW: APPROVED. Same number of tests, all passing.
```

Tutorial: **AI Coding Agents** on [learningquiz.in](https://learningquiz.in).
