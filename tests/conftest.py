"""Shared fixtures: a made-up mini game tree, indexed with the real build scripts."""
import importlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

import sample_tree

REPO = Path(__file__).resolve().parents[1]
TOOLS = REPO / "04_TOOLS"
APP = REPO / "05_APP"
MODULES = ("db_paths", "prefab_builder", "query_api", "context_pack", "project_scaffolder", "mcp_server", "server")

for folder in (TOOLS, APP):
    sys.path.insert(0, str(folder))


def _run(name, root, *args, **env):
    environment = {**os.environ, "ENFUSION_DB_ROOT": str(root), "PYTHONIOENCODING": "utf-8", **env}
    return subprocess.run([sys.executable, str(TOOLS / name), *args], env=environment, cwd=root,
                          capture_output=True, text=True, encoding="utf-8", timeout=120)


@pytest.fixture(scope="session")
def run_tool():
    return _run


@pytest.fixture(scope="session")
def db_root(tmp_path_factory):
    # Space and umlaut on purpose: users keep mods in folders like "Eigene Übungen".
    root = tmp_path_factory.mktemp("data") / "Enfusion DB ü"
    root.mkdir()
    for folder in ("00_META", "03_DATABASE"):
        shutil.copytree(REPO / folder, root / folder)
    sample_tree.write(root)
    lists = tmp_path_factory.mktemp("lists")
    sample_tree.write_lists(lists, sample_tree.game_files())
    for tool, *args in (("build_file_index.py", str(lists)), ("build_catalog.py",), ("build_components_full.py",),
                        ("build_tags.py",), ("build_rig_index.py",)):
        result = _run(tool, root, *args)
        assert result.returncode == 0, f"{tool}: {result.stderr}"
    return root


@pytest.fixture(scope="session")
def load(db_root):
    """Import a tool module that reads its database folder at import time."""
    before = os.environ.get("ENFUSION_DB_ROOT")
    os.environ["ENFUSION_DB_ROOT"] = str(db_root)
    for name in MODULES:
        sys.modules.pop(name, None)
    yield importlib.import_module
    for name in MODULES:
        sys.modules.pop(name, None)
    if before is None:
        del os.environ["ENFUSION_DB_ROOT"]
    else:
        os.environ["ENFUSION_DB_ROOT"] = before
