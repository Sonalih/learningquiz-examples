# Episode 2: Giving the AI Hands (MCP)

Nibbo gets "hands": a real [Model Context Protocol](https://modelcontextprotocol.io) server gives him tools, documents and templates.

| File | What it shows |
|---|---|
| `lunchbox_server.py` | The MCP server: tools `get_orders` (read), `book_meeting` (write), `send_email` (risky), a resource `policy://refunds` and a prompt `polite_reply` |
| `01_discover.py` | Nibbo connects and asks "what can you do?" |
| `02_use_tools.py` | He reads the 3 real orders and the real refund policy |
| `03_permissions.py` | Permission tags: read allowed, write logged, risky blocked until a human approves |

## How to run

First time? Follow the setup steps in the [main README](../../../README.md#how-to-run-the-examples) (Python 3.10+, download, virtual environment). Run only the numbered scripts: each one starts `lunchbox_server.py` by itself.

From the top folder of the repo:

```bash
cd videos/aiintern/ep2-mcp
pip install -r requirements.txt
python 01_discover.py
python 02_use_tools.py
python 03_permissions.py
```

(On macOS and Linux use `python3` if `python` is not found.) No API key or account is needed.

Or run all of them and check they pass: `python run_all.py ep2` from the top folder.

What you should see from `python 03_permissions.py`:

```
get_orders   [READ]  3 orders
book_meeting [WRITE]  Booked 'Investor lunch' at Fri 13:00.
send_email   [RISKY]  BLOCKED: needs a human to approve
```

Tutorial: **MCP** on [learningquiz.in](https://learningquiz.in).
