"""The one command, from an empty folder to a checked database. The Workbench is a stand-in."""
import os
import sqlite3
import sys
import types

import pytest

import find_game
import sample_tree
import update_db
import workbench_export
from conftest import REPO
from fake_game import CORE_SCRIPT, TEXTURE, Workbench, install, set_version
from sample_tree import BASE, BONE, CHILD, CHILD_GUID, MODEL


@pytest.fixture
def steam(tmp_path):
    return install(tmp_path)


def drive_with(free_gb):
    return lambda _path: types.SimpleNamespace(free=free_gb * 1024 ** 3)


def prepare(patch, workbench):
    patch.setattr(update_db.shutil, "disk_usage", drive_with(50))  # independent of the computer that runs the tests
    patch.setattr(workbench_export, "start", workbench.start)
    patch.setattr(find_game, "running_workbench", lambda: False)
    patch.setattr(update_db, "LONGEST_VANILLA_PATH", 60)  # the temporary folders of pytest are long already


@pytest.fixture
def bench(monkeypatch):
    workbench = Workbench()
    prepare(monkeypatch, workbench)
    return workbench


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    """(folder, stand-in) after one run into an empty folder, for the tests that only look at the result."""
    folder = tmp_path_factory.mktemp("built")
    workbench = Workbench()
    with pytest.MonkeyPatch.context() as patch:
        prepare(patch, workbench)
        update_db.update(folder / "Enfusion DB ü", steam=install(folder))
    return folder / "Enfusion DB ü", workbench


@pytest.fixture
def root(tmp_path):
    folder = tmp_path / "Enfusion DB ü"
    folder.mkdir()
    return folder


def query(root, name, sql):
    con = sqlite3.connect(f"{(root / '02_INDEX' / name).as_uri()}?mode=ro", uri=True)
    try:
        return con.execute(sql).fetchall()
    finally:
        con.close()


def snapshot(root):
    return {path.relative_to(root).as_posix(): path.read_bytes()
            for path in root.rglob("*") if path.is_file() and ".update" not in path.parts}


def old_foreign_database(root):
    """A database that was not built by update_db.py, such as one from before this command existed."""
    (root / "01_RAW" / "extracted" / "Prefabs").mkdir(parents=True)
    (root / "01_RAW" / "extracted" / "Prefabs" / "Old.et").write_text("old")
    (root / "02_INDEX").mkdir()
    for name in ("catalog.db", "pak_index.db"):
        with sqlite3.connect(root / "02_INDEX" / name) as con:
            con.execute("CREATE TABLE old(x)")
        con.close()
    (root / "02_INDEX" / "catalog.db-wal").write_bytes(b"left over")
    (root / "02_INDEX" / "something_else.json").write_text("{}")


def test_empty_folder_becomes_a_checked_database(built):
    root, _ = built
    assert query(root, "catalog.db", "SELECT COUNT(*) FROM prefabs") == [(4,)]
    assert query(root, "catalog.db", f"SELECT path, registered FROM guids WHERE guid='{CHILD_GUID}'") == [(CHILD, 1)]
    assert query(root, "file_index.db", f"SELECT addon FROM files WHERE path='{CORE_SCRIPT}'") == [("core",)]
    assert query(root, "rig_index.db", f"SELECT prefab FROM usages WHERE name='{BONE}'") == [(CHILD,)]
    assert (root / "02_INDEX" / "ai_memory_output" / "AI_VANILLA_INDEX.json").is_file()
    assert not (root / ".update").exists()


def test_the_database_knows_its_game_version(built):
    root, _ = built
    meta = dict(query(root, "catalog.db", "SELECT key, value FROM meta"))
    assert (meta["game_version"], meta["steam_build"]) == ("1.9.0.42", "111")
    assert meta["exported_utc"].endswith("Z")
    page = root / "02_INDEX" / "ai_memory_output" / "AI_SYSTEM_ARCHITECTURE.md"
    assert "Game version: `1.9.0.42`" in page.read_text("utf-8")


def test_only_text_is_copied_and_in_one_run(built):
    root, bench = built
    assert {MODEL, TEXTURE} <= {path for path, in query(root, "file_index.db", "SELECT path FROM files")}
    copied = {path.suffix for path in (root / "01_RAW" / "extracted").rglob("*") if path.is_file()}
    assert copied <= set(workbench_export.TEXT)
    assert bench.jobs == [["list", *(f"ext {extension}" for extension in workbench_export.TEXT)]]


def test_full_copies_everything_in_one_run_and_still_reads_only_text(root, steam, bench):
    bench.files["ArmaReforger", MODEL] = b"w_tst_only_in_the_model " + BONE.encode()
    update_db.update(root, steam=steam, full=True)
    assert (root / "01_RAW" / "extracted" / TEXTURE).is_file() and (root / "01_RAW" / "extracted" / MODEL).is_file()
    assert bench.jobs == [["list", "all"]]
    assert query(root, "rig_index.db", "SELECT DISTINCT evidence FROM usages") == [("et-reference",)]


@pytest.mark.parametrize("full, free", [(False, 2), (True, 39)])
def test_a_full_drive_stops_it_before_the_workbench_starts(root, steam, bench, monkeypatch, full, free):
    monkeypatch.setattr(update_db.shutil, "disk_usage", drive_with(free))
    with pytest.raises(find_game.Problem, match="Not enough space"):
        update_db.update(root, steam=steam, full=full)
    assert bench.jobs == []


def test_an_empty_guid_list_keeps_the_old_database(root, steam, bench, monkeypatch):
    old_foreign_database(root)
    before = snapshot(root)
    monkeypatch.setattr(sample_tree, "REGISTERED", {})
    monkeypatch.setattr(sample_tree, "ENGINE_AND_GAME", ())
    with pytest.raises(find_game.Problem, match="GUID"):
        update_db.update(root, steam=steam)
    assert snapshot(root) == before


def test_a_crash_of_the_workbench_keeps_the_old_database(root, steam, bench):
    old_foreign_database(root)
    before = snapshot(root)
    bench.crash_in_run = 1
    with pytest.raises(find_game.Problem, match="Workbench"):
        update_db.update(root, steam=steam)
    assert snapshot(root) == before


def test_without_permission_the_old_database_stays(root, steam, bench):
    old_foreign_database(root)
    before = snapshot(root)
    bench.allow_search = False
    with pytest.raises(find_game.Problem, match="Yes to All"):
        update_db.update(root, steam=steam)
    assert snapshot(root) == before


def test_an_incomplete_file_keeps_the_old_database(root, steam, bench):
    old_foreign_database(root)
    before = snapshot(root)
    bench.cut = BASE
    with pytest.raises(find_game.Problem, match="TST_Rifle_base.et"):
        update_db.update(root, steam=steam)
    assert snapshot(root) == before


def test_foreign_data_is_put_aside_and_not_deleted(root, steam, bench, capsys):
    old_foreign_database(root)
    update_db.update(root, steam=steam)
    aside = next(root.glob("old_data_*"))
    assert (aside / "01_RAW" / "extracted" / "Prefabs" / "Old.et").read_text() == "old"
    assert sorted(path.name for path in (aside / "02_INDEX").iterdir()) == ["catalog.db", "catalog.db-wal", "pak_index.db"]
    assert aside.name in capsys.readouterr().out
    assert (root / "02_INDEX" / "something_else.json").is_file()
    assert query(root, "catalog.db", "SELECT COUNT(*) FROM prefabs") == [(4,)]


def test_second_run_replaces_its_own_data(root, steam, bench):
    update_db.update(root, steam=steam)
    del bench.files["core", CORE_SCRIPT]
    update_db.update(root, steam=steam)
    assert not (root / "01_RAW" / "extracted" / CORE_SCRIPT).exists()
    assert list(root.glob("old_data_*")) == []


def test_a_failed_exchange_brings_everything_back(root, steam, bench, monkeypatch):
    old_foreign_database(root)
    before = snapshot(root)
    real = os.rename

    def rename(source, target):
        if ".update" in str(source) and str(target).endswith("rig_index.db"):
            raise PermissionError(13, "in use", str(target))
        real(source, target)

    monkeypatch.setattr(os, "rename", rename)
    with pytest.raises(find_game.Problem, match="in use"):
        update_db.update(root, steam=steam)
    assert snapshot(root) == before


@pytest.mark.skipif(sys.platform != "win32", reason="only Windows locks open files")
def test_an_open_database_is_noticed_before_the_export(root, steam, bench):
    old_foreign_database(root)
    con = sqlite3.connect(root / "02_INDEX" / "pak_index.db")
    try:
        with pytest.raises(find_game.Problem, match="pak_index.db"):
            update_db.update(root, steam=steam)
    finally:
        con.close()
    assert bench.jobs == []


def test_a_running_workbench_stops_it(root, steam, bench, monkeypatch):
    monkeypatch.setattr(find_game, "running_workbench", lambda: True)
    with pytest.raises(find_game.Problem, match="Close the Workbench"):
        update_db.update(root, steam=steam)
    assert bench.jobs == []


@pytest.mark.skipif(sys.platform != "win32", reason="only Windows limits the length")
def test_a_too_long_folder_is_refused_before_the_export(tmp_path, steam, bench):
    with pytest.raises(find_game.Problem, match="shorter"):
        update_db.update(tmp_path / ("x" * 120), steam=steam)
    assert bench.jobs == []


def test_the_command_reports_problems_without_a_traceback(root, steam, bench, monkeypatch, capsys):
    set_version(steam.parent, "1.9.0.50")
    monkeypatch.setattr(find_game, "steam_folder", lambda: steam)
    monkeypatch.setattr(update_db.db_paths, "ROOT", str(root))
    assert update_db.main([]) == 1
    assert "1.9.0.50" in capsys.readouterr().err


def test_folders_in_the_list_are_no_files_but_unreadable_files_are_reported(tmp_path):
    (tmp_path / "edb_files.tsv").write_text("core\tscripts/Update/1.0.0-1.1.0\t-1\ncore\tscripts/Update/1.0.0-1.1.0/a.c\t5\n")
    assert list(workbench_export.read_list(tmp_path)) == ["scripts/update/1.0.0-1.1.0/a.c"]
    (tmp_path / "edb_files.tsv").write_text("core\tscripts/a.c\t5\ncore\tscripts/b.c\t-1\n")
    with pytest.raises(find_game.Problem, match="scripts/b.c"):
        workbench_export.read_list(tmp_path)


def test_start_stops_only_its_own_process_after_the_limit(tmp_path):
    with pytest.raises(find_game.Problem, match="did not finish"):
        workbench_export.start([sys.executable, "-c", "import time; time.sleep(60)"], tmp_path, 1)


def test_the_addon_searches_only_inside_the_vanilla_addons():
    """An empty search root makes the engine list the whole drive, so every search goes through one guarded place."""
    script = next((REPO / "04_TOOLS" / "export_addon").rglob("*.c")).read_text("utf-8")
    assert script.count("FileIO.FindFiles(") == 1
    find = script[script.index("protected bool Find("):]
    assert find.index("IsAllowed(root)") < find.index("FileIO.FindFiles(")
