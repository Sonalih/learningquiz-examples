# Nibbo, the AI Intern

Code for the six one-hour videos about Nibbo, the AI intern at **Lunchbox London**, a small lunch-delivery startup in Shoreditch.

Every example runs on your own computer with **no API key and no account**. Instead of a paid language model, each script uses a small, rule-based "practice model", so you can see exactly what an agent does at each step. Swap in a real model later; the ideas stay the same.

| Episode | Folder | What you will see |
|---|---|---|
| 1. *The Intern Who Never Sleeps* (AI Agents) | [ep1-ai-agents](ep1-ai-agents) | chatbot vs agent, the think-act-observe loop, memory, planning, a team of agents |
| 2. *Giving the AI Hands* (MCP) | [ep2-mcp](ep2-mcp) | a real MCP server and client: tools, resources, prompts, permissions |
| 3. *The Chatbot That Lied* (RAG) | [ep3-rag](ep3-rag) | chunking, embeddings, search, answers with sources, an eval |
| 4. *Who Deleted the Tests?* (AI Coding Agents) | [ep4-coding-agent](ep4-coding-agent) | a real bug, tests, an agent that cheats, a review that catches it |
| 5. *The 2:58 a.m. Email* (Prompt Injection) | [ep5-prompt-injection](ep5-prompt-injection) | hidden instructions, a naive vs a defended assistant, a red team |
| 6. *The AI Bill* (LLMOps + Recap) | [ep6-recap-llmops](ep6-recap-llmops) | evals and rollback, tracing, the AI bill, the whole Nibbo |

## How to run

First-time setup (Python, download, virtual environment, installs) is in the [main README](../../README.md#how-to-run-the-examples). Then:

```bash
cd videos/aiintern/ep1-ai-agents
python 02_agent_loop.py
```

Or run every script in the series from the top folder of the repo with `python run_all.py`.

Learn each topic step by step at [learningquiz.in](https://learningquiz.in): the **AI Coding Agents**, **MCP** and **LLMOps** tutorials, and **Security of AI Systems** in the Cybersecurity tutorial.
