"""HTTP mode: start the real server process and talk to it like a remote client."""

import asyncio
import json
import os
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

import pytest
from mcp import ClientSession

from portfolio_mcp_server import server

try:
    from mcp.client.streamable_http import streamable_http_client as http_client
except ImportError:  # older mcp releases
    from mcp.client.streamable_http import streamablehttp_client as http_client

ROOT = Path(__file__).resolve().parents[1]


def _free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def test_parser_defaults():
    args = server._build_parser().parse_args([])
    assert args.http is False
    assert args.host == "127.0.0.1"
    assert args.port == 8000


def test_parser_accepts_http_options():
    args = server._build_parser().parse_args(["--http", "--port", "9000", "--host", "0.0.0.0"])
    assert (args.http, args.port, args.host) == (True, 9000, "0.0.0.0")


@pytest.fixture()
def http_server():
    port = _free_port()
    env = {**os.environ, "PORTFOLIO_MCP_OFFLINE": "1", "PYTHONPATH": str(ROOT)}
    proc = subprocess.Popen(
        [sys.executable, "-m", "portfolio_mcp_server.server", "--http", "--port", str(port)],
        cwd=ROOT,
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    base = f"http://127.0.0.1:{port}"
    try:
        for _ in range(150):
            if proc.poll() is not None:
                pytest.fail("the HTTP server exited early")
            try:
                with urllib.request.urlopen(base + "/health", timeout=1) as response:
                    if response.status == 200:
                        break
            except OSError:
                time.sleep(0.2)
        else:
            pytest.fail("the HTTP server did not start in time")
        yield base
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()


def test_health_route(http_server):
    with urllib.request.urlopen(http_server + "/health", timeout=5) as response:
        body = json.loads(response.read())
    assert body["status"] == "ok"
    assert body["project_count"] == len(server.PROJECTS)
    assert body["data_source"] == "bundled"


def test_remote_client_can_list_and_call_tools(http_server):
    async def run():
        async with (
            http_client(http_server + "/mcp") as (read, write, _),
            ClientSession(read, write) as session,
        ):
            await session.initialize()
            tools = {tool.name for tool in (await session.list_tools()).tools}
            result = await session.call_tool(
                "match_job_description", {"job_description": "LangGraph, FastAPI and RAG"}
            )
            return tools, result

    tools, result = asyncio.run(run())
    assert len(tools) == 7
    assert not result.isError