# learningquiz-examples

Runnable code for the [LearningQuiz](https://learningquiz.in) tutorials and the Nibbo videos. Learn IT by doing: open a folder, run a script, see the real output.

## Videos

| Series | Folder | Videos |
|---|---|---|
| Nibbo, the AI Intern | [videos/aiintern](videos/aiintern) | 6 one-hour episodes: The Intern Who Never Sleeps (AI Agents), Giving the AI Hands (MCP), The Chatbot That Lied (RAG), Who Deleted the Tests? (AI Coding Agents), The 2:58 a.m. Email (Prompt Injection), The AI Bill (LLMOps + Recap) |

## Tutorials

| Tutorial | Folder | Examples |
|---|---|---|
| Python tutorial (lessons 1 to 19) | [tutorials/python](tutorials/python) | 54 lesson examples + the Sales CSV report case; Session 0 of the Data Careers videos |
| Data Careers with Python (lessons 1 to 33) | [tutorials/data-careers](tutorials/data-careers) | 141 lesson examples; Sessions 1 to 5 of the Data Careers videos |
| Java tutorial (lessons 1 to 45) | [tutorials/java](tutorials/java) | 115 lesson programs + 6 multithreading examples; Sessions 1 to 4 of the Java videos |
| Spring Boot microservices | [tutorials/spring-boot/lunchbox-microservices](tutorials/spring-boot/lunchbox-microservices) | Session 5 of the Java videos |
| Spring AI | [tutorials/spring-ai/nibbo-backend](tutorials/spring-ai/nibbo-backend) | Session 6 of the Java videos; no API key needed |
| Kafka | [tutorials/kafka/lunchbox-orders](tutorials/kafka/lunchbox-orders) | Session 7 of the Java videos |
| Data structures in Java and Python (free lessons 1 to 15) | [tutorials/data-structures](tutorials/data-structures) | arrays, lists, stacks, queues, hash tables, trees, heaps, garbage collection: every program in both languages |
| Algorithms in Java and Python | [tutorials/algorithms](tutorials/algorithms) | search (binary, KMP, fuzzy, BM25, vector, A*) and prompt engineering (few-shot, token budget, RAG prompt, validate and retry) |
| AWS | [tutorials/aws](tutorials/aws) | the Nibbo AWS sessions: 15 Python examples on a fake AWS (no account needed), and a Java microservice deployed to AWS end to end |

Each lesson folder has its own README with the commands and the output you should see.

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
pip install -r tutorials/data-careers/requirements.txt
pip install -r videos/aiintern/ep2-mcp/requirements.txt
pip install -r videos/aiintern/ep4-coding-agent/requirements.txt
```

The first installs pandas, NumPy, scikit-learn and the other data libraries (Data Careers). The second installs the official MCP Python SDK (AI Intern, Episode 2). The third adds time zone data on Windows (AI Intern, Episode 4) and does nothing on macOS or Linux. The Python tutorial examples and the other AI Intern examples use only Python's standard library. Install only what you need.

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
python run_all.py                  # every example
python run_all.py ep3              # just one episode
python run_all.py data-careers     # just one tutorial
```

You should see a `PASS` line for each script and `0 failed` at the end. Some tutorial examples stop with an error on purpose to show the message; `run_all.py` knows which, and counts them as passing when they do. GitHub runs the same check on Linux, Windows and macOS for every change.

### Java examples

The Java examples need a **JDK** (Java Development Kit), not just a Java runtime:

1. Install a JDK: [Eclipse Temurin](https://adoptium.net) is free. Java 21 runs Java lessons 1 to 40; lessons 41 to 45 need Java 25.
2. Check it: `java -version` should print 21 or higher.
3. Run a program: every Java example is one file, `Demo.java`, and Java runs it directly with no build tool:

```bash
cd tutorials/java/part1-language-basics/01-variables-primitive-types-and-var/ex1
java Demo.java
```

`python run_all.py tutorials/java` runs them all and skips any that need a newer Java than yours.

The Spring Boot, Spring AI and Kafka examples are full projects. In their folder, run `./gradlew test` (on Windows: `gradlew.bat test`). The first run downloads Gradle and the libraries, which takes a few minutes; you only need the JDK.

### If something goes wrong

| Problem | Fix |
|---|---|
| `python: command not found` or `'python' is not recognized` | Use `python3`, or reinstall Python with "Add to PATH" ticked |
| `ModuleNotFoundError: No module named 'mcp'` (or `'pandas'`) | Activate the virtual environment and run step 4 again |
| `ZoneInfoNotFoundError` on Windows | Run `pip install -r videos/aiintern/ep4-coding-agent/requirements.txt` |
| `java: command not found`, or `error: invalid source release` | Install a JDK 21 or newer (step "Java examples") and open a new terminal |
| `No such file or directory` | You are in the wrong folder: `cd` into the episode's folder first, or use `run_all.py` from the top folder |

## Rules for every example

- Runs with no paid API key and no account.
- Every output shown in a video or tutorial comes from really running the code.
- Code and small files only: no videos or large datasets in this repo.

## Licence

MIT: use, change and share the code freely. See [LICENSE](LICENSE).
