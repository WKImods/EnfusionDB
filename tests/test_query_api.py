"""Every query answers on the sample database."""
import json
import sqlite3

import pytest

from sample_tree import (
    BASE, BASE_GUID, BONE, CHILD, COPY_GUID, CORE_COPY, GAME_COPY, GHOST_GUID, GRAPH, MUZZLE_CLASS, RACK, RACK_GUID, SPARE,
)

CALLS = {
    "stats": {},
    "search": {"query": "TST"},
    "get_object": {"type": "prefab", "id": CHILD},
    "resolve_guid": {"guid": BASE_GUID},
    "dependencies": {"id": CHILD, "direction": "both", "transitive": "true"},
    "inheritance": {"type": "prefab", "id": CHILD},
    "component_usage": {"component": MUZZLE_CLASS},
    "component_cooccurrence": {"component": MUZZLE_CLASS},
    "find_similar_prefabs": {"spec": "rifle"},
    "build_prefab_plan": {"spec": "rifle"},
    "provenance": {"id": BASE},
    "rig_search": {"query": BONE},
    "rig_hierarchy": {"prefab": CHILD},
    "animation_graph": {"id": CHILD},
    "read_source": {"class": MUZZLE_CLASS},
    "experimental_status": {},
    "experimental_delta": {},
    "terms": {},
    "wip": {},
    "docs": {},
    "read_doc": {"path": "15_Weapons/README.md"},
}


@pytest.fixture(scope="module")
def api(load):
    return load("query_api")


def result(api, op, **params):
    return api.dispatch(op, params or CALLS[op])["result"]


def test_every_query_is_covered_here(api):
    assert set(CALLS) == set(api.OPS)


@pytest.mark.parametrize("op", sorted(CALLS))
def test_query_answers_without_error(api, op):
    assert "error" not in api.dispatch(op, CALLS[op])


def test_guid_resolves_to_its_prefab(api):
    assert result(api, "resolve_guid")["path"] == BASE


def test_guid_without_any_reference_resolves_too(api):
    assert result(api, "resolve_guid", guid=RACK_GUID) == {
        "guid": RACK_GUID, "path": RACK, "addon": "ArmaReforger", "registered": True, "source": "vanilla"}


def test_guid_in_engine_and_game_names_both_places(api):
    answer = result(api, "resolve_guid", guid=COPY_GUID)
    assert (answer["path"], answer["addon"]) == (GAME_COPY, "ArmaReforger")
    assert answer["also_registered_as"] == [{"addon": "core", "path": CORE_COPY}]


def test_guid_that_is_not_registered_comes_with_a_warning(api):
    answer = api.dispatch("resolve_guid", {"guid": GHOST_GUID})
    assert answer["result"]["registered"] is False
    assert "not registered" in answer["warnings"][0]


def test_prefab_shows_own_and_inherited_components(api):
    answer = result(api, "get_object")
    assert answer["components"] == ["MeshObject", "RigidBody", "RplComponent", "TST_AIControlComponent", MUZZLE_CLASS, "TST_SlotComponent"]
    assert answer["component_count"] == 6
    assert answer["own_components"] == ["MeshObject", "TST_SlotComponent"]
    assert answer["inherited_components"] == {BASE: ["RigidBody", "RplComponent", "TST_AIControlComponent", MUZZLE_CLASS]}
    assert answer["multiplayer_safe"] is True


def test_prefab_shows_what_is_switched_off(api):
    answer = result(api, "get_object", type="prefab", id=SPARE)
    assert answer["disabled_components"] == ["RplComponent"]
    assert answer["multiplayer_safe"] is False
    assert list(answer["inherited_components"]) == [CHILD, BASE]  # nearest first


def test_prefab_keeps_the_components_of_entities_inside_apart(api):
    answer = result(api, "get_object", type="prefab", id=RACK)
    assert answer["components"] == ["ActionsManagerComponent", "MeshObject"]
    assert answer["child_entity_components"] == ["Hierarchy"]


def test_component_usage_counts_heirs_and_lists_own_ones_first(api):
    answer = result(api, "component_usage", component="RplComponent")
    assert (answer["count"], answer["own_count"], answer["inherited_count"], answer["disabled_count"]) == (3, 2, 1, 1)
    assert answer["prefabs"] == [
        {"id": BASE, "inherited": False, "source": "vanilla"},
        {"id": SPARE, "inherited": False, "disabled": True, "source": "vanilla"},
        {"id": CHILD, "inherited": True, "declared_in": BASE, "source": "vanilla"}]


def test_component_usage_finds_entities_inside_prefabs(api):
    answer = result(api, "component_usage", component="Hierarchy")
    assert (answer["count"], answer["child_entity_count"]) == (0, 1)
    assert answer["prefabs"] == [{"id": RACK, "inherited": False, "child_entity": True, "source": "vanilla"}]


def test_engine_components_are_found(api):
    found = result(api, "search", query="RigidBody")["components"]
    assert found == [{"id": "RigidBody", "uses": 3, "own_uses": 1, "source": "vanilla"}]


def test_siblings_count_heirs(api):
    siblings = {s["component"]: s["together"] for s in result(api, "component_cooccurrence", component="RigidBody")["siblings"]}
    assert siblings[MUZZLE_CLASS] == 3
    assert "ActionsManagerComponent" not in siblings


def test_plan_says_what_the_base_already_has(api):
    plan = result(api, "build_prefab_plan")
    needed = {c["name"]: c["in_base"] for c in plan["observed"]["required_components"]}
    base = plan["observed"]["closest_prefab"]
    own = set(result(api, "get_object", type="prefab", id=base)["components"])
    assert needed
    assert needed == {name: name in own for name in needed}
    assert list(needed.values()) == sorted(needed.values())  # what is missing comes first
    assert not any(name in plan["template_et"] for name in needed if name in own)


def test_answers_name_the_game_version(api, db_root, monkeypatch):
    with sqlite3.connect(db_root / "02_INDEX" / "catalog.db") as con:
        con.execute("CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT)")
        con.executemany("INSERT INTO meta VALUES(?,?)", [("game_version", "1.9.0.42"), ("exported_utc", "2027-01-01T06:00:00Z")])
    monkeypatch.setattr(api, "_DATA_VERSION", None)
    try:
        answer = api.dispatch("stats", {})
        assert answer["data_version"] == "vanilla-1.9.0.42"
        assert (answer["result"]["game_version"], answer["result"]["exported_utc"]) == ("1.9.0.42", "2027-01-01T06:00:00Z")
    finally:
        con.execute("DROP TABLE meta")
        con.close()
        api._DATA_VERSION = None


def test_inheritance_lists_child_then_parent(api):
    assert [node["id"] for node in result(api, "inheritance")["chain"]] == [CHILD, BASE]


def test_rig_search_and_hierarchy_name_the_prefab_that_uses_the_bone(api):
    assert [(row["prefab"], row["name"]) for row in result(api, "rig_search")["usages"]] == [(CHILD, BONE)]
    assert [point["name"] for point in result(api, "rig_hierarchy")["points"]] == [BONE]


def test_animation_graph_is_linked(api):
    assert GRAPH in [node["id"] for node in result(api, "animation_graph")["nodes"]]


def test_source_is_found_by_class_name(api):
    assert "SetTestSpeed" in result(api, "read_source")["text"]


def test_source_outside_the_game_tree_is_refused(api):
    answer = api.dispatch("read_source", {"file": "../../00_META/source_policy.json"})
    assert answer["error"]["code"] == "NOT_FOUND"


def test_missing_database_says_what_to_do(tmp_path, run_tool):
    (tmp_path / "02_INDEX").mkdir()
    answer = json.loads(run_tool("query_api.py", tmp_path, "stats").stdout)
    assert answer["error"]["code"] == "MODULE_UNAVAILABLE"
    assert "SETUP.md" in answer["error"]["message"]
    assert list((tmp_path / "02_INDEX").iterdir()) == []


def test_integrity_check_runs_on_the_sample(db_root, run_tool):
    assert "PASS  dangling GUID references: 0" in run_tool("db_integrity_check.py", db_root).stdout


def test_the_register_says_when_it_was_last_checked(api, db_root):
    page = (db_root / "00_META" / "WIP_REGISTER.md").read_text("utf-8")
    answer = api.dispatch("wip", {})["result"]
    assert f"Updated {answer['updated']}" in page
    assert answer["register"] and answer["content_wip"] and answer["index_limitations"]
