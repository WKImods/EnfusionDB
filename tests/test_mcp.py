"""The MCP server offers its tools and answers from the sample database."""
import asyncio

import pytest

from sample_tree import BASE, BASE_GUID, MUZZLE_CLASS


@pytest.fixture(scope="module")
def mcp_server(load):
    return load("mcp_server")


def test_all_tools_are_offered(mcp_server):
    assert len(asyncio.run(mcp_server.app.list_tools())) == 26


def test_a_tool_answers(mcp_server):
    assert mcp_server.enfusion_resolve_guid(BASE_GUID)["result"]["path"] == BASE


def test_source_text_goes_to_the_ai_only_if_the_user_turned_it_on(mcp_server, monkeypatch):
    monkeypatch.delenv("ENFUSION_DB_SHARE_SOURCE", raising=False)
    answer = mcp_server.enfusion_read_source(cls=MUZZLE_CLASS)
    assert answer["error"]["code"] == "TURNED_OFF"
    assert "SetTestSpeed" not in str(answer)
    monkeypatch.setenv("ENFUSION_DB_SHARE_SOURCE", "1")
    assert "SetTestSpeed" in mcp_server.enfusion_read_source(cls=MUZZLE_CLASS)["result"]["text"]


def test_context_pack_uses_the_database(mcp_server):
    pack = mcp_server.enfusion_context_pack("rifle")
    assert "TST_Rifle" in pack
    assert "Comes with the base" in pack


def test_context_pack_prints_in_an_old_windows_console(db_root, run_tool):
    result = run_tool("context_pack.py", db_root, "rifle", PYTHONIOENCODING="cp1252")
    assert result.returncode == 0, result.stderr
    assert "TST_Rifle" in result.stdout


def test_system_docs_are_listed(mcp_server):
    assert len(mcp_server.enfusion_list_docs()) == 24


def test_ai_tools_read_what_the_own_database_built(mcp_server, db_root, run_tool):
    assert run_tool("build_ai_memory.py", db_root).returncode == 0
    names = [entry["name"] for entry in mcp_server.enfusion_list_ai_memory()]
    assert "AI_VANILLA_INDEX.json" in names and len(names) == len(set(names))
    found = mcp_server.enfusion_search_ai_memory("TST_AIControl")
    assert "components" in [hit["kind"] for hit in found["results"]]
    page = mcp_server.enfusion_read_ai_memory("AI_SYSTEM_ARCHITECTURE.md")["content"]
    assert "Behaviour trees: **1**" in page
