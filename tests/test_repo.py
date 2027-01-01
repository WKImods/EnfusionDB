"""Guards for the repo itself: no private paths, no dead links, nothing that must not be published."""
import os
import re
import shutil
import subprocess
import sys
import warnings

import pytest

from conftest import REPO, TOOLS


def tracked(*suffixes):
    names = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=REPO,
                           capture_output=True, text=True, encoding="utf-8", check=True).stdout.splitlines()
    return [REPO / name for name in names if name.endswith(suffixes) and (REPO / name).is_file()]


CODE = [path for path in tracked(".py", ".cmd", ".html") if path.parent.name != "tests"]


def test_no_fixed_user_or_drive_paths_in_code():
    fixed = re.compile(r"(?i)\b[a-z]:[\\/]+(users|enfusiondb)\b")
    found = [f"{path.name}:{number}" for path in CODE
             for number, line in enumerate(path.read_text("utf-8").splitlines(), 1) if fixed.search(line)]
    assert found == []


@pytest.mark.parametrize("path", [p for p in CODE if p.suffix == ".py"], ids=lambda p: p.name)
def test_code_compiles_without_warnings(path):
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        compile(path.read_text("utf-8"), str(path), "exec")


def test_doc_links_lead_somewhere():
    broken = []
    for doc in tracked(".md"):
        text = re.sub(r"```.*?```|`[^`\n]*`", "", doc.read_text("utf-8"), flags=re.S)
        for target in re.findall(r"\[[^\]]+\]\(([^)\s]+)\)", text):
            file = target.split("#")[0]
            if file and not re.match(r"[a-z]+:", file) and not (doc.parent / file).exists():
                broken.append(f"{doc.relative_to(REPO).as_posix()} -> {target}")
    assert broken == []


@pytest.mark.parametrize("tool", ["compliance_check.py", "verify_repo_clean.py"])
def test_publishing_rules_hold(tool):
    environment = {k: v for k, v in os.environ.items() if k != "ENFUSION_DB_ROOT"}
    result = subprocess.run([sys.executable, str(TOOLS / tool)], env={**environment, "PYTHONIOENCODING": "utf-8"},
                            cwd=REPO, capture_output=True, text=True, encoding="utf-8", timeout=60)
    assert result.returncode == 0, result.stdout


@pytest.mark.parametrize("code", ["import imagecodecs", "from lz4 import block", "ARCHIVE = 'data.pak'"])
def test_a_tool_that_reads_compiled_game_files_is_noticed(tmp_path, code):
    for folder in ("00_META", "04_TOOLS", "05_APP"):
        shutil.copytree(REPO / folder, tmp_path / folder, ignore=shutil.ignore_patterns("__pycache__", "*.exe"))
    (tmp_path / "04_TOOLS" / "new_tool.py").write_text(code + "\n", "utf-8")
    result = subprocess.run([sys.executable, str(TOOLS / "compliance_check.py")], capture_output=True, text=True, encoding="utf-8",
                            env={**os.environ, "ENFUSION_DB_ROOT": str(tmp_path), "PYTHONIOENCODING": "utf-8"}, timeout=60)
    assert result.returncode == 1
    assert "new_tool.py" in result.stdout
