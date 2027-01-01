"""Builds or updates the whole database from your installed Arma Reforger. One command:

    python 04_TOOLS/update_db.py

Needs Arma Reforger and Arma Reforger Tools from Steam. The official Workbench copies the files. It asks for your permission first.
Everything is built in the folder .update and checked there. Only then it takes the place of the old database,
so a failed run changes nothing.
"""
import argparse
import os
import shutil
import sqlite3
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import db_paths
import find_game
import workbench_export
from find_game import Problem

HERE = Path(__file__).resolve().parent
DATABASES = ("catalog.db", "file_index.db", "rig_index.db")
NEW = ("01_RAW/extracted", *(f"02_INDEX/{name}" for name in DATABASES), "02_INDEX/ai_memory_output", "02_INDEX/catalog_build.log")
# pak_index.db is the file index of databases from before this command existed
OLD = NEW + ("02_INDEX/pak_index.db",
             *(f"02_INDEX/{name}{end}" for name in (*DATABASES, "pak_index.db") for end in ("-wal", "-shm")))
LONGEST_VANILLA_PATH = 165  # 163 in 1.9.0.42
WINDOWS_PATH_LIMIT = 259


def say(text):
    print(f"[{time.strftime('%H:%M:%S')}] {text}", flush=True)


def check_before(root, out, full):
    if find_game.running_workbench():
        raise Problem("Close the Workbench first. Two of them would disturb each other.")
    if sys.platform == "win32" and len(str(out)) + 1 + LONGEST_VANILLA_PATH > WINDOWS_PATH_LIMIT:
        raise Problem(f"The path {root} is too long for Windows together with the paths of the game. "
                      "Move the database to a shorter one, for example directly onto a drive.")
    for path in (root / name for name in OLD if name.endswith(".db")):
        try:
            if path.exists():
                os.rename(path, path)  # Windows refuses this while another program has the file open
        except OSError:
            raise Problem(f"{path} is in use. Close the app and every AI client that uses the database.") from None
    root.mkdir(parents=True, exist_ok=True)
    needed = 40 if full else 3
    if shutil.disk_usage(root).free < needed * 1024 ** 3:
        raise Problem(f"Not enough space: about {needed} GB must be free on the drive of {root}.")


def run_tool(name, new, *args):
    result = subprocess.run([sys.executable, str(HERE / name), *map(str, args)], capture_output=True, text=True,
                            encoding="utf-8", errors="replace",
                            env={**os.environ, "ENFUSION_DB_ROOT": str(new), "PYTHONIOENCODING": "utf-8"})
    if result.returncode:
        raise Problem(f"{name} failed:\n{(result.stdout + result.stderr).strip()[-2000:]}")


def check_copies(out, wanted):
    def complete(path, size):
        try:
            return os.path.getsize(out / path) == size
        except OSError:
            return False

    bad = [path for _addon, path, size in wanted if not complete(path, size)]
    if bad:
        raise Problem(f"{len(bad)} of {len(wanted)} files were not copied completely, for example {bad[0]}.")


def export_files(install, work, full):
    say("The Workbench copies the files, this takes a few minutes.\n"
        '           If it opens the window "Script Authorization Required", answer "Yes to All": '
        "its script EDB_ExportPlugin.c searches and copies the files.")
    wanted_lines = ["all"] if full else [f"ext {extension}" for extension in workbench_export.TEXT]
    profile, copied, missing = workbench_export.export(install, work, ["list", *wanted_lines], 7200 if full else 900)
    files = workbench_export.read_list(profile)
    wanted = [file for path, file in files.items() if full or path.endswith(workbench_export.TEXT)]
    if not wanted:
        raise Problem("The Workbench found no files. If it asked for permission, start again and answer \"Yes to All\".")
    if missing:
        raise Problem(f"The Workbench did not copy {len(missing)} files, for example {missing[0]}.")
    check_copies(profile / "out", wanted)
    say(f"{copied} files copied, {len(files)} listed")
    return profile


def write_meta(new, install):
    con = sqlite3.connect(new / "02_INDEX" / "catalog.db")
    con.execute("CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT)")
    con.executemany("INSERT INTO meta VALUES(?,?)", {
        "built_by": "update_db.py",
        "game_version": install.version,
        "tools_version": install.tools_version,
        "steam_build": install.build,
        "exported_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }.items())
    con.commit()
    con.close()


def built_by_this_tool(root):
    catalog = root / "02_INDEX" / "catalog.db"
    if not catalog.is_file():
        return False
    # immutable: leaves no -shm file next to the old database
    con = sqlite3.connect(f"{catalog.absolute().as_uri()}?immutable=1", uri=True)
    try:
        return con.execute("SELECT value FROM meta WHERE key='built_by'").fetchone() == ("update_db.py",)
    except sqlite3.Error:
        return False
    finally:
        con.close()


def exchange(root, new, aside):
    """Moves the old data aside and the new data in. Undoes every step if one of them fails."""
    steps = [(root / name, aside / name) for name in OLD if os.path.lexists(root / name)]
    steps += [(new / name, root / name) for name in NEW if (new / name).exists()]
    done = []
    try:
        for source, target in steps:
            target.parent.mkdir(parents=True, exist_ok=True)
            os.rename(source, target)
            done.append((source, target))
    except OSError as error:
        for source, target in reversed(done):
            os.rename(target, source)
        remove_empty(aside)
        raise Problem(f"The new database could not take the place of the old one: {error}. "
                      "Close every program that uses the folder and start again.") from None


def remove_empty(folder):
    for path, _folders, _files in os.walk(folder, topdown=False):
        try:
            os.rmdir(path)
        except OSError:
            pass  # not empty


def update(root, steam=None, game=None, tools=None, full=False, ignore_version=False):
    root = Path(root).absolute()
    install = find_game.locate(steam, game, tools, ignore_version)
    say(f"Arma Reforger {install.version} in {install.game}")
    temporary = root / ".update"
    work, new = temporary / "wb", temporary / "new"
    check_before(root, work / "profile" / "out", full)
    if temporary.exists():
        shutil.rmtree(temporary)

    profile = export_files(install, work, full)
    (new / "01_RAW").mkdir(parents=True)
    os.rename(profile / "out", new / "01_RAW" / "extracted")

    say("Building the indexes")
    run_tool("build_file_index.py", new, profile)
    for tool in ("build_catalog.py", "build_components_full.py", "build_tags.py", "build_rig_index.py"):
        run_tool(tool, new)
    write_meta(new, install)
    run_tool("build_ai_memory.py", new)
    say("Checking the new database")
    run_tool("db_integrity_check.py", new)

    own = built_by_this_tool(root)
    aside = root / f"old_data_{time.strftime('%Y-%m-%d_%H%M%S')}"
    exchange(root, new, aside)
    shutil.rmtree(temporary, ignore_errors=True)
    if aside.exists():
        if own:
            shutil.rmtree(aside, ignore_errors=True)
        if aside.exists():
            say(f"The previous data is in {aside}. Delete this folder if you do not need it any more.")
    say(f"Done: the database in {root} is on version {install.version}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--game", help="folder of Arma Reforger, if Steam does not know it")
    parser.add_argument("--tools", help="folder of Arma Reforger Tools, if Steam does not know it")
    parser.add_argument("--full", action="store_true", help="also copy models, textures, sounds and terrain (about 35 GB). No tool here opens them")
    parser.add_argument("--ignore-version", action="store_true", help="go on if game and tools differ in version")
    options = parser.parse_args(argv)
    try:
        update(db_paths.ROOT, None, options.game, options.tools, options.full, options.ignore_version)
    except (Problem, KeyboardInterrupt) as problem:
        print(f"\n{str(problem) or 'Stopped.'}\nThe existing database was not changed.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
