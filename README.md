# learningquiz-examples

Runnable code for the [LearningQuiz](https://learningquiz.in) tutorials and the Nibbo videos. Learn IT by doing: open a folder, run a script, see the real output.

## Videos

| Series | Folder | Videos |
|---|---|---|
| Nibbo, the AI Intern | [videos/aiintern](videos/aiintern) | 6 one-hour episodes: The Intern Who Never Sleeps (AI Agents), Giving the AI Hands (MCP), The Chatbot That Lied (RAG), Who Deleted the Tests? (AI Coding Agents), The 2:58 a.m. Email (Prompt Injection), The AI Bill (LLMOps + Recap) |

## Tutorials

Examples for the tutorials on learningquiz.in will be added here, one tutorial at a time.

## How to run the examples

### 1. Install Python

You need **Python 3.10 or newer**. Check what you have:

```bash
python --version
```

If you see 3.10 or higher, skip to step 2. If not, download it from [python.org/downloads](https://www.python.org/downloads/). On Windows, tick **"Add python.exe to PATH"** in the installer. On macOS and Linux the command may be `python3` instead of `python`: use that everywhere below.

### 2. Download this repo

With Git:

```bash
git clone https://github.com/Sonalih/learningquiz-examples.git
cd learningquiz-examples
```

Without Git: click the green **Code** button on GitHub, choose **Download ZIP**, unzip it and open a terminal in the unzipped folder.

### 3. Create a virtual environment (recommended)

This keeps the packages for these examples separate from the rest of your computer.

Windows (PowerShell or Command Prompt):

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS and Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

You will see `(.venv)` at the start of the line. Run the activate command again each time you open a new terminal.

### 4. Install what the examples need

```bash
pip install -r videos/aiintern/ep2-mcp/requirements.txt
pip install -r videos/aiintern/ep4-coding-agent/requirements.txt
```

The first installs the official MCP Python SDK (Episode 2). The second adds time zone data on Windows (Episode 4) and does nothing on macOS or Linux. Every other example uses only Python's standard library.

### 5. Run one example

Go into the episode's folder and run a script:

```bash
cd videos/aiintern/ep1-ai-agents
python 02_agent_loop.py
```

Each episode's README lists its scripts and the output you should see.

### 6. Run everything at once

From the top folder of the repo:

```bash
python run_all.py          # every example
python run_all.py ep3      # just one episode
```

You should see a `PASS` line for each script and `21 passed, 0 failed` at the end. GitHub runs the same check on Linux, Windows and macOS for every change.

### If something goes wrong

| Problem | Fix |
|---|---|
| `python: command not found` or `'python' is not recognized` | Use `python3`, or reinstall Python with "Add to PATH" ticked |
| `ModuleNotFoundError: No module named 'mcp'` | Activate the virtual environment and run step 4 again |
| `ZoneInfoNotFoundError` on Windows | Run `pip install -r videos/aiintern/ep4-coding-agent/requirements.txt` |
| `No such file or directory` | You are in the wrong folder: `cd` into the episode's folder first, or use `run_all.py` from the top folder |

## Rules for every example

- Runs with no paid API key and no account.
- Every output shown in a video or tutorial comes from really running the code.
- Code and small files only: no videos or large datasets in this repo.

## Licence

MIT: use, change and share the code freely. See [LICENSE](LICENSE).
