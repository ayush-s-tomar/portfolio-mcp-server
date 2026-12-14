"""The browser demo (docs/matcher.js) must give the same answers as the server."""

import json
import shutil
import subprocess
from pathlib import Path

import pytest

from portfolio_mcp_server import server

ROOT = Path(__file__).resolve().parents[1]
NODE = shutil.which("node")

JOB_DESCRIPTIONS = [
    "We need an engineer with LangGraph, FastAPI and RAG experience to build agents.",
    "Python, Groq, FastAPI",
    "Looking for voice assistant experience: Whisper, speech, WebSocket and Redis.",
    "Fine-tuning with LoRA and Hugging Face transformers; evals and observability a plus.",
    "React and Next.js frontend, Supabase, vector database, automation with n8n.",
    "Experienced COBOL mainframe operator",
    "AI Engineer: multi-agent systems, LLM apps, CrewAI, Tavily, Streamlit, Docker.",
    "NLP engineer: natural language processing with transformers and Python.",
]
QUERIES = ["LangGraph and FastAPI", "RAG", "voice", "Groq, Streamlit", "frontend + backend", "nlp", "zzz"]

SCRIPT = """
const M = require(process.argv[2]);
const input = JSON.parse(require("fs").readFileSync(0, "utf8"));
const out = {
  synonyms: M.SYNONYMS,
  jd: input.jds.map((jd) => M.matchJobDescription(input.projects, jd, 5)),
  search: input.queries.map((q) => M.searchByStack(input.projects, q).map((p) => p.name)),
};
process.stdout.write(JSON.stringify(out));
"""


@pytest.mark.skipif(NODE is None, reason="node is not installed")
def test_browser_matcher_matches_the_server(tmp_path):
    payload = {"projects": server.PROJECTS, "jds": JOB_DESCRIPTIONS, "queries": QUERIES}
    runner = tmp_path / "run.js"
    runner.write_text(SCRIPT, encoding="utf-8")
    run = subprocess.run(
        [NODE, str(runner), str(ROOT / "docs" / "matcher.js")],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    js = json.loads(run.stdout)
    expected = {key: list(value) for key, value in server.SYNONYMS.items()}
    assert js["synonyms"] == expected, "SYNONYMS differ: run python scripts/sync_demo_synonyms.py"
    for jd, js_result in zip(JOB_DESCRIPTIONS, js["jd"], strict=True):
        py = server.match_job_description(jd)
        assert js_result["requirements_detected"] == py["requirements_detected"], jd
        assert [(m["name"], m["score"], m["matched"]) for m in js_result["matches"]] == [
            (m["name"], m["score"], m["matched"]) for m in py["matches"]
        ], jd
    for query, names in zip(QUERIES, js["search"], strict=True):
        py_names = [r["name"] for r in server.search_projects_by_stack(query) if "name" in r]
        assert names == py_names, query