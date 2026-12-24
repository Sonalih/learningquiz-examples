# Episode 2: MCP in One Hour

Nibbo gets "hands": a real [Model Context Protocol](https://modelcontextprotocol.io) server gives him tools, documents and templates.

```bash
pip install -r requirements.txt   # the official MCP Python SDK, version 2
python 01_discover.py
```

| File | What it shows |
|---|---|
| `lunchbox_server.py` | The MCP server: tools `get_orders` (read), `book_meeting` (write), `send_email` (risky), a resource `policy://refunds` and a prompt `polite_reply` |
| `01_discover.py` | Nibbo connects and asks "what can you do?" |
| `02_use_tools.py` | He reads the 3 real orders and the real refund policy |
| `03_permissions.py` | Permission tags: read allowed, write logged, risky blocked until a human approves |

The client scripts start the server for you over standard input and output, so you only run the numbered scripts.

Tutorial: **MCP** on [learningquiz.in](https://learningquiz.in).
