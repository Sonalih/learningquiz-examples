# Episode 1: The Intern Who Never Sleeps (AI Agents)

Nibbo joins Lunchbox London as an AI intern and learns what makes an agent more than a chatbot.

| Script | Scene in the video |
|---|---|
| `01_chatbot_vs_agent.py` | "Check today's orders": the chatbot invents 42 sandwiches, the agent reads the real 3 orders |
| `02_agent_loop.py` | Nibbo's thought bubbles: think, act, observe, repeat |
| `03_memory_backpack.py` | The backpack (context window) fills up and Nibbo forgets the biggest client |
| `04_plan_then_act.py` | Planning lunch for the investor meeting, ending with a human approval |
| `05_team_of_agents.py` | Lead Nibbo hands jobs to Support, Orders and Marketing Nibbo |

## How to run

First time? Follow the setup steps in the [main README](../../../README.md#how-to-run-the-examples) (Python 3.10+, download, virtual environment). No installs needed.

From the top folder of the repo:

```bash
cd videos/aiintern/ep1-ai-agents
python 01_chatbot_vs_agent.py
python 02_agent_loop.py
python 03_memory_backpack.py
python 04_plan_then_act.py
python 05_team_of_agents.py
```

(On macOS and Linux use `python3` if `python` is not found.) No API key or account is needed.

Or run all of them and check they pass: `python run_all.py ep1` from the top folder.

What you should see from `python 02_agent_loop.py`:

```
GOAL: How many vegan lunches are due before noon?
...
Turn 4
  THINK:   Done. 2 vegan lunches are due before noon.
```

Tutorial: **AI Coding Agents** on [learningquiz.in](https://learningquiz.in).
