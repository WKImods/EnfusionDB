"""Builds 02_INDEX/file_index.db from the two lists of the export addon. Started by update_db.py.

  files(addon, path, name, ext, size)   every vanilla file, also the ones that were not extracted
  resources(addon, path, guid)          every registered resource with its GUID

Usage: build_file_index.py <folder with edb_files.tsv and edb_resources.tsv>
"""
import os
import sqlite3
import sys
from pathlib import Path

import db_paths


class Spelling:
    """Spells paths like the folders on disk.

    The engine addon writes configs/ and ui/, the game Configs/ and UI/. On disk each is one folder,
    and the catalog takes its paths from there.
    """

    def __init__(self, extracted):
        self.known = {"": ""}
        for folder, folders, files in os.walk(extracted):
            base = os.path.relpath(folder, extracted).replace("\\", "/")
            for name in folders + files:
                path = name if base == "." else f"{base}/{name}"
                self.known.setdefault(path.lower(), path)

    def of(self, path):
        found = self.known.get(path.lower())
        if found is None:
            folder, _, name = path.rpartition("/")
            parent = self.of(folder) if folder else ""
            found = self.known[path.lower()] = f"{parent}/{name}" if parent else name
        return found


def read(path):
    with open(path, encoding="utf-8") as lines:
        return [line.rstrip("\n").split("\t") for line in lines]


def main(lists):
    db_paths.require_extracted()
    spelling = Spelling(db_paths.EXTRACTED)
    files = {}
    for addon, path, size in read(lists / "edb_files.tsv"):
        if size == "-1":
            continue  # a folder
        path = spelling.of(path)
        name = path.rpartition("/")[2]
        files.setdefault(path, (addon, path, name, os.path.splitext(name)[1].lower(), int(size)))
    resources = [(addon, spelling.of(path), resource[1:17].upper())
                 for addon, path, resource in read(lists / "edb_resources.tsv") if resource.startswith("{")]

    Path(db_paths.FILE_INDEX).unlink(missing_ok=True)
    con = sqlite3.connect(db_paths.FILE_INDEX)
    con.execute("CREATE TABLE files(addon TEXT, path TEXT PRIMARY KEY, name TEXT, ext TEXT, size INTEGER)")
    con.execute("CREATE TABLE resources(addon TEXT, path TEXT, guid TEXT)")
    con.executemany("INSERT INTO files VALUES(?,?,?,?,?)", files.values())
    con.executemany("INSERT INTO resources VALUES(?,?,?)", resources)
    con.execute("CREATE INDEX ix_files_ext ON files(ext)")
    con.execute("CREATE INDEX ix_resources_guid ON resources(guid)")
    con.execute("CREATE INDEX ix_resources_path ON resources(path)")
    con.commit()
    con.close()
    print(f"file index: {len(files)} files, {len(resources)} resources")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]))
