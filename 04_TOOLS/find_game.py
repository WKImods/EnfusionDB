"""Finds Arma Reforger and Arma Reforger Tools through Steam and reads their versions."""
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

GAME, TOOLS = ("1874880", "Arma Reforger"), ("1874910", "Arma Reforger Tools")
GAME_EXE = "ArmaReforgerSteam.exe"
WORKBENCH_EXE = Path("Workbench") / "ArmaReforgerWorkbenchSteamDiag.exe"

# StateFlags in the Steam manifest
INSTALLED = 4
UNFINISHED = 32 | 128 | 256 | 512 | 1024  # files missing, files corrupt, update running, paused or started


class Problem(Exception):
    """Something the user can solve. The message says how."""


@dataclass
class Install:
    game: Path
    workbench: Path
    version: str
    tools_version: str
    build: str


def steam_folder():
    if sys.platform != "win32":
        return None
    import winreg
    for hive, key, value in ((winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam", "SteamPath"),
                             (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Valve\Steam", "InstallPath")):
        try:
            with winreg.OpenKey(hive, key) as handle:
                return Path(winreg.QueryValueEx(handle, value)[0])
        except OSError:
            continue
    return None


def libraries(steam):
    try:
        text = (Path(steam) / "steamapps" / "libraryfolders.vdf").read_text("utf-8")
    except (OSError, TypeError):
        return []
    return [Path(path.replace("\\\\", "\\")) for path in re.findall(r'"path"\s+"([^"]+)"', text)]


def manifest(folder, app):
    """Entries of the Steam manifest that belongs to a folder below steamapps/common, {} without one."""
    try:
        text = (Path(folder).parent.parent / f"appmanifest_{app[0]}.acf").read_text("utf-8", "replace")
    except OSError:
        return {}
    return dict(re.findall(r'"(\w+)"\s+"([^"]*)"', text))


def find_app(app, given, steam, option):
    if given:
        return Path(given)
    for library in libraries(steam):
        entries = manifest(library / "steamapps" / "common" / app[1], app)
        if entries:
            return library / "steamapps" / "common" / entries.get("installdir", app[1])
    raise Problem(f"{app[1]} was not found in your Steam libraries. Install it in Steam "
                  f"or name its folder: {option} \"<folder>\"")


def file_version(exe):
    try:
        data = Path(exe).read_bytes()
    except OSError:
        raise Problem(f"{exe} is missing. Let Steam check the files, or name the right folder.") from None
    # The text entry, because the number in the header leaves out the build (1.9.0.0)
    found = re.search(re.escape("FileVersion".encode("utf-16-le")) + rb"\0+((?:[0-9.]\0)+)", data)
    if not found:
        raise Problem(f"{exe} has no version number. Let Steam check the files.")
    return found.group(1).decode("utf-16-le")


def locate(steam=None, game=None, tools=None, ignore_version=False):
    steam = steam or steam_folder()
    game = find_app(GAME, game, steam, "--game")
    tools = find_app(TOOLS, tools, steam, "--tools")
    for app, folder in ((GAME, game), (TOOLS, tools)):
        flags = int(manifest(folder, app).get("StateFlags") or INSTALLED)
        if not flags & INSTALLED or flags & UNFINISHED:
            raise Problem(f"Steam has not finished installing or updating {app[1]}. Wait for it and start again.")
    found = Install(game, tools / WORKBENCH_EXE, file_version(game / GAME_EXE), file_version(tools / WORKBENCH_EXE),
                    manifest(game, GAME).get("buildid", ""))
    if found.version != found.tools_version and not ignore_version:
        raise Problem(f"The game is version {found.version}, the tools are {found.tools_version}. Update both in Steam. "
                      "If one of them has no update yet, --ignore-version tries it anyway.")
    return found


def running_workbench():
    if sys.platform != "win32":
        return False
    tasks = subprocess.run(["tasklist", "/FO", "CSV", "/NH"], capture_output=True, text=True, errors="replace").stdout
    return "ArmaReforgerWorkbench" in tasks
