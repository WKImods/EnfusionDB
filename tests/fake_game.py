"""An invented Steam installation and a stand-in for the Workbench. No file of the real game is involved."""
import struct
from pathlib import Path

import sample_tree

TEXTURE = "Assets/TST/TST_Rifle_BCR.edds"
CORE_SCRIPT = "scripts/Core/TST_Core.c"


def _exe(path: Path, version: str) -> None:
    major, minor = map(int, version.split(".")[:2])
    path.parent.mkdir(parents=True, exist_ok=True)
    # As in the real files: the number in the header has no build (1.9.0.0), only the text has it
    path.write_bytes(b"MZ" + bytes(50) + struct.pack("<4I", 0xFEEF04BD, 0x10000, major << 16 | minor, 0)
                     + "FileVersion\0\0".encode("utf-16-le") + version.encode("utf-16-le") + bytes(40))


def set_version(folder: Path, version: str) -> None:
    _exe(folder / "Library ü" / "steamapps" / "common" / "Arma Reforger" / "ArmaReforgerSteam.exe", version)


def install(folder: Path, version="1.9.0.42", flags="4") -> Path:
    """Returns the Steam folder. The game is in a second library, as on most computers."""
    steam, library = folder / "Steam", folder / "Library ü"
    (steam / "steamapps").mkdir(parents=True)
    escaped = [str(path).replace("\\", "\\\\") for path in (steam, library)]
    (steam / "steamapps" / "libraryfolders.vdf").write_text(
        '"libraryfolders"\n{\n "0"\n {\n  "path"  "%s"\n }\n "1"\n {\n  "path"  "%s"\n }\n}\n' % tuple(escaped), "utf-8")
    for app, name, build in (("1874880", "Arma Reforger", "111"), ("1874910", "Arma Reforger Tools", "222")):
        (library / "steamapps" / "common" / name).mkdir(parents=True)
        (library / "steamapps" / f"appmanifest_{app}.acf").write_text(
            f'"AppState"\n{{\n "appid" "{app}"\n "StateFlags" "{flags}"\n "installdir" "{name}"\n "buildid" "{build}"\n}}\n', "utf-8")
    set_version(folder, version)
    _exe(library / "steamapps" / "common" / "Arma Reforger Tools" / "Workbench" / "ArmaReforgerWorkbenchSteamDiag.exe", version)
    return steam


class Workbench:
    """Does what the export addon does, without the Workbench. `start` replaces workbench_export.start."""

    def __init__(self):
        self.files = {**sample_tree.game_files(),
                      ("ArmaReforger", TEXTURE): b"DDS invented",
                      ("core", CORE_SCRIPT): b"class TST_Core\n{\n}\n"}
        self.jobs = []
        self.allow_search = True
        self.crash_in_run = None
        self.cut = None

    def start(self, command, cwd, limit):
        profile = Path(command[command.index("-profile") + 1]) / "profile"
        job = (profile / "edb_job.txt").read_text("utf-8").splitlines()
        self.jobs.append(job)
        if self.crash_in_run == len(self.jobs):
            (profile / "edb_report.txt").write_text("", "utf-8")
            return 3
        if "list" in job:
            sample_tree.write_lists(profile, self.files if self.allow_search else {})
        text = [line[4:] for line in job if line.startswith("ext ")]
        copied = 0
        for (_addon, name), data in self.files.items() if self.allow_search else ():
            if "all" not in job and not name.endswith(tuple(text)):
                continue
            target = profile / "out" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data[:3] if name == self.cut else data)
            copied += 1
        report = [f"copied\t{copied}", "failed\t0", "done"]
        (profile / "edb_report.txt").write_text("\n".join(report) + "\n", "utf-8")
        return 0
