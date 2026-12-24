# Nibbo, the AI Intern: AI Agents series

Code for the six one-hour videos about Nibbo, the AI intern at **Lunchbox London**, a small lunch-delivery startup in Shoreditch.

Every example runs on your own computer with **no API key and no account**. Instead of a paid language model, each script uses a small, rule-based "practice model", so you can see exactly what an agent does at each step. Swap in a real model later; the ideas stay the same.

| Episode | Folder | What you will see |
|---|---|---|
| 1. AI Agents in One Hour: *The Intern Who Never Sleeps* | [ep1-ai-agents](ep1-ai-agents) | chatbot vs agent, the think-act-observe loop, memory, planning, a team of agents |
| 2. MCP in One Hour: *Giving the AI Hands* | [ep2-mcp](ep2-mcp) | a real MCP server and client: tools, resources, prompts, permissions |
| 3. RAG in One Hour: *The Chatbot That Lied to a Customer* | [ep3-rag](ep3-rag) | chunking, embeddings, search, answers with sources, an eval |
| 4. *My AI Wrote the Code. Who Fixes the Bug?* | [ep4-coding-agent](ep4-coding-agent) | a real bug, tests, an agent that cheats, a review that catches it |
| 5. Prompt Injection: *The Email That Hacked the AI* | [ep5-prompt-injection](ep5-prompt-injection) | hidden instructions, a naive vs a defended assistant, a red team |
| 6. Recap: *Everything About AI Agents in One Hour* | [ep6-recap-llmops](ep6-recap-llmops) | evals and rollback, tracing, the AI bill, the whole Nibbo |

## How to run

You need Python 3.10 or newer.

```bash
cd videos/ai-agents-series/ep1-ai-agents
python 02_agent_loop.py
```

Episode 2 uses the official MCP Python SDK:

```bash
pip install -r ep2-mcp/requirements.txt
```

To run every script in the series and see which pass, go to the top of the repo and run `python run_all.py`.

Learn each topic step by step at [learningquiz.in](https://learningquiz.in): the **AI Coding Agents**, **MCP** and **LLMOps** tutorials, and **Security of AI Systems** in the Cybersecurity tutorial.
