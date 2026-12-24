"""Ep 2, step 2: Nibbo uses his new hands: reads real orders and the real policy.

Run: python 02_use_tools.py
"""
import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).with_name("lunchbox_server.py"))])


async def main():
    async with stdio_client(SERVER) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            res = await session.call_tool("get_orders", {"day": "2026-12-24"})
            orders = res.structured_content["result"]
            print(f"get_orders -> {len(orders)} orders")
            for o in orders:
                print(f"  #{o['id']} {o['meal']} ({o['office']})")
            policy = await session.read_resource("policy://refunds")
            print("\npolicy://refunds ->", policy.contents[0].text)


asyncio.run(main())
