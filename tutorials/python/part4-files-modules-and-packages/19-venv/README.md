# Lesson 19: Virtual environments and pip

From the **Python tutorial** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 0, Python for Data**.

This lesson has no script to run: you practise it by setting up the environment for every other example in this repo.

Windows (PowerShell or Command Prompt):

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r tutorials/data-careers/requirements.txt
pip list
```

macOS and Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r tutorials/data-careers/requirements.txt
pip list
```

You should see `(.venv)` at the start of the line, and `pip list` should show pandas, NumPy and the other libraries. Leave with `deactivate`.
