# learningquiz-examples

Runnable code for the [LearningQuiz](https://learningquiz.in) tutorials and the Nibbo videos. Learn IT by doing: open a folder, run a script, see the real output.

## Videos

| Series | Folder | Videos |
|---|---|---|
| Nibbo, the AI Intern (AI agents) | [videos/ai-agents-series](videos/ai-agents-series) | 6 one-hour episodes: agents, MCP, RAG, AI coding agents, prompt injection, recap and LLMOps |

## Tutorials

Examples for the tutorials on learningquiz.in will be added here, one tutorial at a time.

## Run everything at once

```bash
pip install -r videos/ai-agents-series/ep2-mcp/requirements.txt
pip install -r videos/ai-agents-series/ep4-coding-agent/requirements.txt
python run_all.py          # every example
python run_all.py ep3      # just one episode
```

GitHub runs the same check on Linux, Windows and macOS for every change.

## Rules for every example

- Runs with no paid API key and no account.
- Every output shown in a video or tutorial comes from really running the code.
- Code and small files only: no videos or large datasets in this repo.

## Licence

MIT: use, change and share the code freely. See [LICENSE](LICENSE).
