"""Where the database lives. Every tool takes its paths from here.

The folder is, in this order: ENFUSION_DB_ROOT, the folder above 05_APP when running as the
standalone .exe, otherwise the repo this file is in.
"""
import os
import sys


def find_root(env, frozen_exe, here):
    chosen = (env.get("ENFUSION_DB_ROOT") or "").strip().strip('"').strip()
    return chosen or os.path.dirname(os.path.dirname(os.path.abspath(frozen_exe or here)))


ROOT = find_root(os.environ, sys.executable if getattr(sys, "frozen", False) else None, __file__)
EXTRACTED = os.path.join(ROOT, "01_RAW", "extracted")
INDEX = os.path.join(ROOT, "02_INDEX")
CATALOG = os.path.join(INDEX, "catalog.db")
FILE_INDEX = os.path.join(INDEX, "file_index.db")
RIG_INDEX = os.path.join(INDEX, "rig_index.db")
EXPERIMENTAL_INDEX = os.path.join(INDEX, "experimental_index.db")
DOCS = os.path.join(ROOT, "03_DATABASE")


def require_extracted():
    """Stop before an existing catalog is replaced by an empty one."""
    if not any(files for _dir, _dirs, files in os.walk(EXTRACTED)):
        raise SystemExit("No extracted game files in %s. See SETUP.md." % EXTRACTED)
    os.makedirs(INDEX, exist_ok=True)


def missing_database(*paths):
    """Message naming the first index that is not built yet, or None.

    Ask before sqlite3.connect: merely opening a missing file creates an empty one.
    """
    for path in paths:
        if not os.path.isfile(path):
            return "Database not built yet: %s is missing. See SETUP.md." % path
    return None


def require_catalog():
    message = missing_database(CATALOG)
    if message:
        raise SystemExit(message)
