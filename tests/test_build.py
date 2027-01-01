"""The build scripts turn an extracted tree into the indexes, wherever the folder is."""
import json
import re
import shutil
import sqlite3

import pytest

from sample_tree import (
    BASE, BASE_GUID, BONE, CHILD, CHILD_GUID, COPY_GUID, FILES, GAME_COPY, GHOST_GUID, MODEL, MUZZLE_CLASS, RACK, SPARE, game_files,
)


def ro(root, name):
    return sqlite3.connect(f"{(root / '02_INDEX' / name).as_uri()}?mode=ro", uri=True)


def test_catalog_knows_the_parent_prefab(db_root):
    row = ro(db_root, "catalog.db").execute("SELECT parent_path FROM prefabs WHERE path=?", (CHILD,)).fetchone()
    assert row == (BASE,)


def test_catalog_knows_the_parent_class(db_root):
    row = ro(db_root, "catalog.db").execute("SELECT parent FROM classes WHERE name=?", (MUZZLE_CLASS,)).fetchone()
    assert row == ("ScriptComponent",)


def test_the_guid_decides_about_the_parent_and_not_the_text_next_to_it(db_root):
    con = ro(db_root, "catalog.db")
    assert con.execute("SELECT entity_class, parent_path FROM prefabs WHERE path=?", (SPARE,)).fetchone() == ("GenericEntity", CHILD)
    assert con.execute("SELECT dst_path FROM refs WHERE dst_guid=?", (CHILD_GUID,)).fetchall() == [(CHILD,)]


def test_an_entity_inside_a_prefab_is_not_its_parent(db_root):
    con = ro(db_root, "catalog.db")
    assert con.execute("SELECT entity_class, parent_guid, parent_path FROM prefabs WHERE path=?", (RACK,)).fetchone() == ("GenericEntity", "", "")


def test_every_registered_guid_is_known(db_root):
    guids = {guid: (path, registered) for guid, path, registered in ro(db_root, "catalog.db").execute("SELECT * FROM guids")}
    assert guids[CHILD_GUID] == (CHILD, 1)
    assert guids[COPY_GUID] == (GAME_COPY, 1)  # the game wins over the engine
    assert guids[GHOST_GUID] == ("UI/TST/not_registered.edds", 0)


def components(root, prefab):
    return {comp: rest for comp, *rest in ro(root, "catalog.db").execute(
        "SELECT comp, inherited, declared_in, child, disabled FROM components_resolved WHERE prefab=?", (prefab,))}


def test_components_say_where_they_come_from(db_root):
    assert components(db_root, CHILD) == {
        MUZZLE_CLASS: [1, BASE, 0, 0], "RplComponent": [1, BASE, 0, 0], "RigidBody": [1, BASE, 0, 0],
        "TST_AIControlComponent": [1, BASE, 0, 0], "MeshObject": [0, CHILD, 0, 0], "TST_SlotComponent": [0, CHILD, 0, 0]}


def test_a_component_that_is_switched_off_says_so(db_root):
    found = components(db_root, SPARE)
    assert found["RplComponent"] == [0, SPARE, 0, 1]
    assert found["MeshObject"] == [1, CHILD, 0, 0]
    assert found["RigidBody"] == [2, BASE, 0, 0]


def test_components_of_entities_inside_are_kept_apart_and_actions_are_none(db_root):
    assert components(db_root, RACK) == {
        "MeshObject": [0, RACK, 0, 0], "ActionsManagerComponent": [0, RACK, 0, 0], "Hierarchy": [0, RACK, 1, 0]}


def test_rig_index_comes_from_the_text_of_the_prefabs_alone(db_root):
    con = ro(db_root, "rig_index.db")
    assert con.execute("SELECT prefab, model, field FROM usages WHERE name=?", (BONE,)).fetchall() == [(CHILD, MODEL, "PivotID")]
    assert {name for name, in con.execute("SELECT name FROM sqlite_master WHERE type='table'")} == {"meta", "usages", "edges"}


def test_file_index_names_the_addon_instead_of_the_archive(db_root):
    row = ro(db_root, "file_index.db").execute("SELECT addon, name, ext, size FROM files WHERE path=?", (MODEL,)).fetchone()
    assert row == ("ArmaReforger", "TST_Rifle.xob", ".xob", len(game_files()["ArmaReforger", MODEL]))


def test_file_index_keeps_the_registered_guids(db_root):
    assert (BASE_GUID, BASE) in ro(db_root, "file_index.db").execute("SELECT guid, path FROM resources").fetchall()


def test_file_index_spells_paths_like_the_extracted_files(tmp_path, run_tool):
    """The engine writes configs/, the game Configs/. On disk both are the folder that came first."""
    (tmp_path / "01_RAW" / "extracted" / "Configs" / "TST").mkdir(parents=True)
    (tmp_path / "01_RAW" / "extracted" / "Configs" / "TST" / "a.conf").write_text("x")
    (tmp_path / "edb_files.tsv").write_text(
        "core\tconfigs/tst\t-1\ncore\tconfigs/tst/A.conf\t1\ncore\tconfigs/tst/b.edds\t2\nArmaReforger\tUI/c.edds\t3\ncore\tui/c.edds\t4\n")
    (tmp_path / "edb_resources.tsv").write_text("")
    result = run_tool("build_file_index.py", tmp_path, str(tmp_path))
    assert result.returncode == 0, result.stderr
    assert ro(tmp_path, "file_index.db").execute("SELECT addon, path, size FROM files ORDER BY path").fetchall() == [
        ("core", "Configs/TST/a.conf", 1), ("core", "Configs/TST/b.edds", 2), ("ArmaReforger", "UI/c.edds", 3)]


def test_integrity_check_notices_a_damaged_extraction(db_root, tmp_path, run_tool):
    copy = tmp_path / "copy"
    for folder in ("01_RAW", "02_INDEX"):
        shutil.copytree(db_root / folder, copy / folder)
    assert run_tool("db_integrity_check.py", copy).returncode == 0
    (copy / "01_RAW" / "extracted" / BASE).write_text("cut")
    result = run_tool("db_integrity_check.py", copy)
    assert result.returncode == 1
    assert BASE in result.stdout


def test_every_prefab_gets_tags(db_root):
    assert ro(db_root, "catalog.db").execute("SELECT COUNT(*) FROM tags WHERE kind='prefab'").fetchone() == (4,)


def test_components_get_tags_by_all_prefabs_that_have_them(db_root):
    tags = dict(ro(db_root, "catalog.db").execute("SELECT id, score FROM tags WHERE kind='component'"))
    assert tags["RigidBody"] == 3
    assert "TST_TakeAction" not in tags


def test_ai_memory_is_written_below_the_database_folder(db_root, run_tool):
    result = run_tool("build_ai_memory.py", db_root)
    assert result.returncode == 0, result.stderr
    index = json.loads((db_root / "02_INDEX" / "ai_memory_output" / "AI_VANILLA_INDEX.json").read_text("utf-8"))
    assert index["counts"]["behavior_trees"] == 1
    assert index["components"] == [{"name": "TST_AIControlComponent", "prefab_usage_count": 1, "inherited_count": 2}]


def test_ai_pages_can_be_passed_on(db_root, run_tool):
    assert run_tool("build_ai_memory.py", db_root).returncode == 0
    folder = db_root / "02_INDEX" / "ai_memory_output"
    architecture = (folder / "AI_SYSTEM_ARCHITECTURE.md").read_text("utf-8")
    companions = re.findall(r"^- `([^`]+)`", architecture.partition("## Companion files")[2], re.M)
    assert sorted(companions + ["AI_SYSTEM_ARCHITECTURE.md"]) == sorted(f.name for f in folder.iterdir())
    for page in folder.glob("*.md"):
        assert str(db_root) not in page.read_text("utf-8"), page.name


def test_experimental_index_holds_only_the_difference(db_root, tmp_path, run_tool):
    experimental = tmp_path / "experimental"
    shutil.copytree(db_root / "01_RAW" / "extracted", experimental)
    added = "Prefabs/Weapons/Rifles/TST_Rifle_new.et"
    (experimental / added).write_text(FILES[BASE], "utf-8")
    result = run_tool("build_experimental_index.py", db_root, ENFUSION_EXPERIMENTAL_ROOT=str(experimental))
    assert result.returncode == 0, result.stderr
    assert ro(db_root, "experimental_index.db").execute("SELECT path FROM new_prefabs").fetchall() == [(added,)]


def test_catalog_asks_for_the_file_index_first(tmp_path, run_tool):
    (tmp_path / "01_RAW" / "extracted").mkdir(parents=True)
    (tmp_path / "01_RAW" / "extracted" / "a.et").write_text("GenericEntity {\n}\n")
    result = run_tool("build_catalog.py", tmp_path)
    assert result.returncode != 0
    assert "file_index.db" in result.stderr
    assert not (tmp_path / "02_INDEX" / "catalog.db").exists()


def test_build_without_extracted_data_keeps_the_old_catalog(tmp_path, run_tool):
    old = tmp_path / "02_INDEX" / "catalog.db"
    old.parent.mkdir()
    old.write_bytes(b"old")
    result = run_tool("build_catalog.py", tmp_path)
    assert result.returncode != 0
    assert "SETUP.md" in result.stderr
    assert old.read_bytes() == b"old"


@pytest.mark.parametrize("tool", ["build_components_full.py", "build_tags.py", "build_rig_index.py"])
def test_follow_up_tools_ask_for_the_catalog_first(tool, tmp_path, run_tool):
    (tmp_path / "02_INDEX").mkdir()
    result = run_tool(tool, tmp_path)
    assert result.returncode != 0
    assert "SETUP.md" in result.stderr
    assert list((tmp_path / "02_INDEX").iterdir()) == []
