"""The local search app answers over HTTP."""
import json
import threading
import urllib.request
from urllib.parse import quote

import pytest

from sample_tree import BASE, CHILD, RACK, RACK_GUID, SPARE


@pytest.fixture(scope="module")
def server(load):
    return load("server")


@pytest.fixture(scope="module")
def get(server):
    with server.socketserver.ThreadingTCPServer(("127.0.0.1", 0), server.H) as httpd:
        threading.Thread(target=httpd.serve_forever, daemon=True).start()

        def fetch(path):
            with urllib.request.urlopen(f"http://127.0.0.1:{httpd.server_address[1]}{path}", timeout=10) as reply:
                return reply.read().decode("utf-8")

        yield fetch
        httpd.shutdown()


def test_start_page_is_served(get):
    assert "<html" in get("/").lower()


def test_stats(get):
    assert json.loads(get("/api/stats"))["prefabs"] == 4


def test_prefab_detail(get):
    detail = json.loads(get("/api/detail?type=prefab&id=" + quote(CHILD)))
    assert detail["parent_path"] == BASE
    assert detail["preview"]["available"]
    assert "thumb" not in detail


def test_prefab_detail_says_where_components_come_from(get):
    detail = json.loads(get("/api/detail?type=prefab&id=" + quote(SPARE)))
    places = {c["name"]: (c["inherited"], c["declared_in"], c["disabled"]) for c in detail["components"]}
    assert places["RplComponent"] == (0, SPARE, 1)
    assert places["RigidBody"] == (2, BASE, 0)
    assert detail["multiplayer_safe"] is False
    assert {s["name"]: s["inherited"] for s in detail["scripts"]}["TST_MuzzleComponent"] is True


def test_preview_shows_what_the_prefab_declares(get):
    preview = json.loads(get("/api/detail?type=prefab&id=" + quote(RACK)))["preview"]
    assert preview["components"] == ["ActionsManagerComponent", "MeshObject"]  # not those of the entity inside
    preview = json.loads(get("/api/detail?type=prefab&id=" + quote(SPARE)))["preview"]
    assert (preview["root_entity"], preview["parent"]["path"]) == ("GenericEntity", CHILD)
    assert preview["components"] == ["RplComponent"]


def test_component_detail_counts_heirs(get):
    detail = json.loads(get("/api/detail?type=component&id=RigidBody"))
    assert (detail["count"], detail["own_count"]) == (3, 1)
    assert [p["id"] for p in detail["used_by"]] == [BASE, CHILD, SPARE]


def test_registered_guid_is_found(get):
    assert json.loads(get("/api/guid?g=" + RACK_GUID))["path"] == RACK


def test_query_api_is_reachable_through_the_app(get):
    assert json.loads(get("/api/v1/search?query=TST_Rifle"))["result"]["prefabs"]


def test_prefab_builder_is_reachable_through_the_app(get):
    assert json.loads(get("/api/build?q=rifle"))["category"] == "weapon"


def test_new_project_is_created_below_the_database_folder(get, db_root):
    answer = json.loads(get("/api/scaffold?name=TestMod&idea=rifle&confirm=CREATE"))
    assert "error" not in answer
    assert (db_root / "06_GENERATED_PROJECTS" / "TestMod").is_dir()


def test_missing_database_says_what_to_do(server, tmp_path, monkeypatch):
    missing = tmp_path / "catalog.db"
    monkeypatch.setattr(server, "CAT", str(missing))
    with pytest.raises(RuntimeError, match="SETUP.md"):
        server.db()
    assert not missing.exists()


def test_update_button_names_the_update_command(get):
    page = get("/")
    assert "launch-manager" not in page
    assert "update_db.py" in page


def test_app_starts_no_program(server):
    assert not hasattr(server, "subprocess")
