"""Ep 2, step 1: Nibbo plugs in and asks the server "what can you do?".

Run: python 01_discover.py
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
            info = await session.initialize()
            print("Connected to:", info.server_info.name)
            print("\nTOOLS (actions):")
            for t in (await session.list_tools()).tools:
                print(f"  {t.name:<12} {t.description}")
            print("\nRESOURCES (things to read):")
            for r in (await session.list_resources()).resources:
                print(f"  {r.uri}")
            print("\nPROMPTS (templates):")
            for p in (await session.list_prompts()).prompts:
                print(f"  {p.name}")


asyncio.run(main())
