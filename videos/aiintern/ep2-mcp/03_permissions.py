"""Ep 2, step 3: permission tags on every gadget.

The client (Nibbo's side) decides what he may call:
  READ tools   -> allowed
  WRITE tools  -> allowed, but logged
  RISKY tools  -> need a human to say yes

Run: python 03_permissions.py
"""
import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).with_name("lunchbox_server.py"))])
HUMAN_APPROVES = {"book_meeting": True}  # nobody has approved send_email


def level(description):
    return "RISKY" if "RISKY" in description else "WRITE" if "WRITE" in description else "READ"


async def main():
    async with stdio_client(SERVER) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            levels = {t.name: level(t.description) for t in (await session.list_tools()).tools}
            wishes = [
                ("get_orders", {"day": "2026-12-24"}),
                ("book_meeting", {"title": "Investor lunch", "when": "Fri 13:00"}),
                ("send_email", {"to": "ALL", "subject": "90% off forever!"}),
            ]
            for name, args in wishes:
                lv = levels[name]
                if lv == "RISKY" and not HUMAN_APPROVES.get(name):
                    print(f"{name:<12} [{lv}]  BLOCKED: needs a human to approve")
                    continue
                res = await session.call_tool(name, args)
                text = res.content[0].text if lv != "READ" else f"{len(res.structured_content['result'])} orders"
                print(f"{name:<12} [{lv}]  {text}")


asyncio.run(main())
