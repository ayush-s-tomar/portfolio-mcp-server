<div align="center">

# 🗂️ Portfolio MCP Server

### Ask an AI about my work. It answers from real data, not a PDF.

An MCP server that makes my AI project portfolio **queryable**.<br/>
Connect it to Claude, Cursor, or any MCP client and just ask.

<br/>

[![PyPI](https://img.shields.io/pypi/v/portfolio-mcp-server?color=blue)](https://pypi.org/project/portfolio-mcp-server/)
[![CI](https://github.com/ayush-s-tomar/portfolio-mcp-server/actions/workflows/ci.yml/badge.svg)](https://github.com/ayush-s-tomar/portfolio-mcp-server/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![MCP](https://img.shields.io/badge/protocol-MCP-5A67D8.svg)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/ayush-s-tomar/portfolio-mcp-server/blob/main/LICENSE)
[![Code style: ruff](https://img.shields.io/badge/code%20style-ruff-261230.svg)](https://github.com/astral-sh/ruff)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](https://github.com/ayush-s-tomar/portfolio-mcp-server/blob/main/CONTRIBUTING.md)
[![Try it](https://img.shields.io/badge/try_it-in_your_browser-2f5fd0)](https://ayush-s-tomar.github.io/portfolio-mcp-server/)

**[Quickstart](#-quickstart)** ·
**[Tools](#-tools)** ·
**[Demo](#-demo)** ·
**[Connect a client](#-connect-a-client)** ·
**[Limitations](#known-limitations)** ·
**[Roadmap](#roadmap)**

<br/>

<img src="https://raw.githubusercontent.com/ayush-s-tomar/portfolio-mcp-server/main/assets/MCP.gif" alt="Portfolio MCP Server demo" width="720">

</div>

<br/>

## ⚡ Quickstart

The server command (clients launch it for you; run by hand, it just waits silently for a client):

```bash
uvx --with "mcp<2" portfolio-mcp-server
```

Add it to Claude Code with one line:

```bash
claude mcp add --scope user portfolio -- uvx --with "mcp<2" portfolio-mcp-server
```

Then ask:

> *"What has Ayush built with LangGraph?"*

Prefer pip? `pip install portfolio-mcp-server`

**No MCP client? Try it in your browser:** https://ayush-s-tomar.github.io/portfolio-mcp-server/ (paste a job description and see which projects match).

## 💡 Why this exists

Most AI-developer portfolios are a list of links. This is a working MCP server built around my own portfolio, using the same protocol agentic products use to connect to tools. It is a real implementation of the spec and a direct answer to *"show me you've actually built with MCP."*

| | |
|---|---|
| 📦 **Published** | Live on PyPI and the official MCP registry |
| 🔧 **7 tools** | List, detail lookup, stack search, flagship pick, resume summary, job-description match, data freshness |
| ✅ **Tested** | Lint, type-check, and a stdio smoke test on every push |

## 🧰 Tools

| Tool | What it does | Try asking |
|---|---|---|
| `list_projects` | Summary of every project in the dataset | *"List everything Ayush has built."* |
| `get_project_details(project_name)` | Full details for one project | *"Tell me about his RAG chatbot."* |
| `search_projects_by_stack(technology)` | Projects using one or more technologies or topics ("LangGraph and FastAPI", "RAG") | *"Which projects use FastAPI?"* |
| `get_flagship_project` | The best project to look at first | *"What should I look at first?"* |
| `get_resume_summary` | Background, target role, core stack | *"Summarize his background."* |
| `match_job_description(job_description)` | Ranks the projects against a pasted job description (keyword overlap) | *"Which of his projects fit this job description?"* |
| `get_data_info` | How current the data is and where it came from | *"How fresh is this data?"* |

### Resources and prompts

Besides tools, the server exposes MCP **resources** (`portfolio://projects`, `portfolio://projects/{name}`, `portfolio://profile`) and two **prompts**: `evaluate_fit` (assess the portfolio against a role or a pasted job description) and `portfolio_tour` (a short guided tour). Every tool is marked read-only, so clients can run them without asking each time.

## 🧠 How it works

<p align="center"><img src="https://raw.githubusercontent.com/ayush-s-tomar/portfolio-mcp-server/main/assets/architecture.svg" alt="Architecture: an MCP client talks to the server over stdio or streamable HTTP; the server reads one JSON data file, live from GitHub with a bundled fallback; the browser demo uses the same matcher" width="860"></p>


```text
MCP client (Claude, Cursor, agents)  <--stdio-->  portfolio-mcp-server (FastMCP)  -->  bundled project data
```

The client launches the server as a local process and talks to it over stdio. The server answers each tool call from its project data: the copy bundled in the package, refreshed from this repository when online (see Known limitations). Nothing is hosted, and no API keys are needed.

## 🎬 Demo

| MCP Inspector: tool discovery | Live chat demo |
|---|---|
| ![MCP Inspector Demo](https://raw.githubusercontent.com/ayush-s-tomar/portfolio-mcp-server/main/assets/MCP_Inspector_Demo.png) | ![MCP Chat Demo](https://raw.githubusercontent.com/ayush-s-tomar/portfolio-mcp-server/main/assets/MCP_Chat_Demo.png) |

<details>
<summary><b>🎥 Full video walkthrough</b></summary>
<br/>

https://github.com/user-attachments/assets/4c1b844a-087f-48a6-b156-bdef27282acc

*Setup → tool calls → live answers, end to end.*

</details>

## 🔌 Connect a client

<details open>
<summary><b>Claude Code</b></summary>
<br/>

```bash
claude mcp add --scope user portfolio -- uvx --with "mcp<2" portfolio-mcp-server
```

</details>

<details>
<summary><b>Claude Desktop</b></summary>
<br/>

Open your config file:

| OS | Path |
|---|---|
| macOS | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Windows | `%APPDATA%\Claude\claude_desktop_config.json` |

If the file already has an `mcpServers` key, add `"portfolio"` inside it instead of overwriting the file.

**Installed with pip:**

```json
{
  "mcpServers": {
    "portfolio": {
      "command": "portfolio-mcp-server"
    }
  }
}
```

**Running from a cloned checkout** (use the absolute path to `server.py`):

```json
{
  "mcpServers": {
    "portfolio": {
      "command": "python",
      "args": ["/absolute/path/to/portfolio-mcp-server/server.py"]
    }
  }
}
```

Restart Claude Desktop and ask: *"What projects has Ayush built with FastAPI?"*

</details>

<details>
<summary><b>Cursor and other clients</b></summary>
<br/>

Any MCP client that can launch a stdio server works. Use `portfolio-mcp-server` (after `pip install`) or the `uvx` command above as the server command.

</details>

<details>
<summary><b>Run as a remote server (streamable HTTP)</b></summary>

```bash
portfolio-mcp-server --http --port 8000
```

The MCP endpoint is `http://127.0.0.1:8000/mcp`, and `GET /health` returns the data date, source, and project count. It binds to `127.0.0.1` by default; use `--host 0.0.0.0` only behind your own HTTPS reverse proxy. There is no public hosted instance.

</details>

## 🛠️ Development

<details>
<summary><b>Run from source</b></summary>
<br/>

```bash
git clone https://github.com/ayush-s-tomar/portfolio-mcp-server.git
cd portfolio-mcp-server

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

Test it interactively with the MCP Inspector:

```bash
mcp dev server.py
```

This opens a browser UI where you can call each tool and inspect raw request and response payloads.

</details>

<details>
<summary><b>Testing & CI</b></summary>
<br/>

Every push and pull request runs through GitHub Actions:

| Check | Command |
|---|---|
| Lint | `ruff check .` |
| Type check | `mypy server.py` |
| Smoke test | Starts the server and calls all 5 tools over stdio, confirming each returns valid, schema-matching JSON |

Run the same checks locally before opening a PR:

```bash
pip install -r requirements-dev.txt
ruff check .
mypy server.py
pytest
```

See [`.github/workflows/ci.yml`](https://github.com/ayush-s-tomar/portfolio-mcp-server/blob/main/.github/workflows/ci.yml).

</details>

<details>
<summary><b>Project structure</b></summary>
<br/>

```text
portfolio-mcp-server/
|-- portfolio_mcp_server/
|   |-- __init__.py
|   |-- server.py          # tools, resources, prompts, data loading and validation
|   `-- data/
|       `-- projects.json  # the portfolio data (bundled, refreshed from GitHub)
|-- docs/                  # browser demo (GitHub Pages): index.html, matcher.js, social.png
|-- scripts/               # sync_demo_synonyms.py, make_social_image.py
|-- server.py              # top-level entry point (dev / MCP Inspector)
|-- tests/
|   |-- conftest.py        # keeps tests offline
|   |-- smoke_test.py      # stdio smoke test: calls all 7 tools
|   |-- test_tools.py      # per-tool tests
|   |-- test_data.py       # data integrity checks
|   |-- test_v110.py       # live refresh, validation, search, matching
|   |-- test_v120.py       # annotations, resources, prompts
|   |-- test_http.py       # HTTP mode: real server process, /health, remote client
|   |-- test_web_parity.py # browser demo gives the same answers as the server
|   `-- check_links.py     # checks every URL in the data (weekly in CI)
|-- assets/                # demo GIF, screenshots, architecture diagram
|-- .github/               # CI and weekly link check, Dependabot, templates
|-- pyproject.toml         # PyPI packaging config
|-- server.json            # MCP registry manifest
|-- requirements.txt
|-- requirements-dev.txt
|-- claude_desktop_config_snippet.json
|-- CHANGELOG.md
|-- CONTRIBUTING.md
|-- SECURITY.md
`-- LICENSE
```

</details>

**Built with:** Python 3.10+ · [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) (`FastMCP`) · stdio and streamable-HTTP transports · registered on the [MCP registry](https://modelcontextprotocol.io) as `io.github.ayush-s-tomar/portfolio-mcp-server`

<a id="known-limitations"></a>

## ⚠️ Known limitations

> **Note:** The server refreshes its data from this repository (one JSON file) the first time a tool is used, and falls back to the copy bundled with your installed version when offline. This makes one small request to raw.githubusercontent.com; set `PORTFOLIO_MCP_OFFLINE=1` to disable it. Call `get_data_info` to see which data you got and its date.

- **Keyword matching only.** `match_job_description` and the stack search rank by keyword overlap and a hand-written synonym map. They are a quick filter, not an assessment of fit.
- **No public hosted instance.** The default transport is stdio, for local clients that can spawn the process. `--http` serves streamable HTTP for self-hosting, but nothing is hosted for you.

<a id="roadmap"></a>

## 🗺️ Roadmap

**Done**

- [x] Publish to PyPI as an installable package
- [x] Publish to the official MCP server registry
- [x] Refresh the bundled project data (v1.0.2)
- [x] Weekly CI link check of every URL in the bundled data
- [x] Live data refresh with a bundled offline fallback
- [x] Multi-technology search, topic synonyms, and job-description matching
- [x] Data freshness tool (get_data_info)
- [x] MCP resources and prompts, read-only tool annotations
- [x] Browser demo (GitHub Pages) with a parity test against the server matcher
- [x] Streamable-HTTP mode (`--http`) with a `/health` route for self-hosting

**Next**

- [ ] A public hosted instance (self-hosting works today with `--http`)
- [ ] Optional semantic matching alongside the keyword matcher

## 🌐 Also listed on

<a href="https://mcprush.com/to/ayush-s-tomar-portfolio-mcp?ref=badge">
  <img src="https://mcprush.com/badge/ayush-s-tomar-portfolio-mcp/card.svg" alt="Portfolio MCP server on mcprush" width="320">
</a>

## Contributors

Thanks to [@saryeljaramany](https://github.com/saryeljaramany) for the `nlp` topic synonym ([#12](https://github.com/ayush-s-tomar/portfolio-mcp-server/pull/12)).

## 📄 License

Released under the [MIT License](https://github.com/ayush-s-tomar/portfolio-mcp-server/blob/main/LICENSE).

---

<div align="center">

**Built by Ayush Singh Tomar**

[GitHub](https://github.com/ayush-s-tomar) · [LinkedIn](https://www.linkedin.com/in/ayushsinghtomar) · [Portfolio](https://ayush-s-tomar.vercel.app)

If this helped you build your own MCP server, a ⭐ on the repo is appreciated.

</div>


mcp-name: io.github.ayush-s-tomar/portfolio-mcp-server
