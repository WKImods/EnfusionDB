"""Starts the official Workbench without a window and lets the export addon copy vanilla files."""
import shutil
import subprocess
import sys
from pathlib import Path

from find_game import Problem

ADDON = Path(__file__).with_name("export_addon")
TEXT = (".et", ".c", ".conf", ".emat", ".layout", ".ct", ".bt")


def start(command, cwd, limit):
    """Runs the command and returns its exit code. Stops this one process if it takes longer than limit seconds."""
    hidden = None
    if sys.platform == "win32":
        hidden = subprocess.STARTUPINFO()
        hidden.dwFlags = subprocess.STARTF_USESHOWWINDOW
    process = subprocess.Popen([str(part) for part in command], cwd=cwd, startupinfo=hidden)
    try:
        return process.wait(limit)
    except subprocess.TimeoutExpired:
        raise Problem(f"The Workbench did not finish within {limit // 60 or 1} minutes. "
                      "If it asked a question in a window, start again and answer it.") from None
    finally:
        if process.poll() is None:
            process.kill()
            process.wait()


def read_list(profile):
    """{path in lower case: (addon, path, size)}. The game comes first in the list and wins over the engine."""
    files, without_size = {}, []
    for line in (profile / "edb_files.tsv").read_text("utf-8").splitlines():
        addon, path, size = line.split("\t")
        if size == "-1":
            without_size.append(path.lower())
        else:
            files.setdefault(path.lower(), (addon, path, int(size)))
    folders = set()
    for path in files:
        folder = path.rpartition("/")[0]
        while folder and folder not in folders:
            folders.add(folder)
            folder = folder.rpartition("/")[0]
    unreadable = [path for path in without_size if path not in folders]
    if unreadable:
        raise Problem(f"The Workbench could not read {len(unreadable)} files, for example {unreadable[0]}. "
                      "Let Steam check the files of the game.")
    return files


def export(install, work, job, limit=900):
    """Runs one job and returns (profile folder, number of copied files, files that were not copied).

    The job lines are explained in the script of the addon.
    """
    profile = work / "profile"
    profile.mkdir(parents=True, exist_ok=True)
    shutil.copytree(ADDON, work / "addon", dirs_exist_ok=True)  # the Workbench writes into the addon folder
    report = profile / "edb_report.txt"
    report.unlink(missing_ok=True)
    (profile / "edb_job.txt").write_text("\n".join(job) + "\n", "utf-8")
    code = start([install.workbench, "-wbModule=ResourceManager", "-wbsilent", "-gproj", work / "addon" / "addon.gproj",
                  "-profile", work, "-plugin=EDB_ExportPlugin"], install.game, limit)

    lines = report.read_text("utf-8").splitlines() if report.is_file() else []
    if "done" not in lines:
        reason = "; ".join(line.split("\t", 1)[1] for line in lines if line.startswith("error\t"))
        raise Problem(f"The export in the Workbench stopped ({reason or f'exit code {code}'}). "
                      f"Make sure that Steam is running. Details: {work / 'logs'}")
    copied = next(int(line.split("\t")[1]) for line in lines if line.startswith("copied\t"))
    return profile, copied, [line.split("\t", 1)[1] for line in lines if line.startswith("not copied\t")]
