"""
build_catalog.py - semantic catalog over the extracted vanilla tree.

One streaming pass over the text resources (.et .c .conf .emat .layout) that builds a
SQLite catalog powering the search app and later documentation:
  guids       GUID  -> resource path         (all registered ones from file_index.db, registered=1;
                                              the rest from inline "{GUID}path" references, registered=0)
  refs        src_path -> (dst_guid,dst_path) dependency graph
  prefabs     .et path -> entity_class, parent(GUID/path)   (inheritance)
  components  .et path -> component class     (old heuristic *Component, only for the experimental index;
                                              everything else uses components_resolved)
  classes     .c class -> parent, file, modifiers            (script class hierarchy)

The GUID decides, as in the engine: the path text next to it can be from before the file was moved.

Read-only on the tree; writes 02_INDEX/catalog.db. Needs file_index.db. Rerunnable (drops+rebuilds).
"""
import os, re, sys, time, sqlite3

import db_paths

EXTRACTED = db_paths.EXTRACTED
DB        = db_paths.CATALOG
LOG       = os.path.join(db_paths.INDEX, "catalog_build.log")

REF   = re.compile(r'"\{([0-9A-Fa-f]{16})\}([^"]*)"')
# The first line of a prefab: Class ["{own GUID}own path"] [: "{parent GUID}parent path"] {
# Further down the same pattern means an entity inside the prefab.
HEAD  = re.compile(r'\s*(\w+)(?:\s+"\{[0-9A-Fa-f]{16}\}[^"]*")?\s*(?::\s*"\{([0-9A-Fa-f]{16})\}([^"]*)"\s*)?\{')
COMP  = re.compile(r'\b(\w*Component)\b\s+"\{[0-9A-Fa-f]{16}\}"')
CLASS = re.compile(
    r'^\s*((?:(?:sealed|modded|private|protected|final)\s+)*)class\s+(\w+)'
    r'\s*(?:<[^>]*>)?\s*(?::\s*(\w+))?', re.M)

TEXT_EXTS = (".et", ".c", ".conf", ".emat", ".layout")


def log(m):
    line = "[%s] %s" % (time.strftime("%H:%M:%S"), m)
    print(line, flush=True)
    try:
        open(LOG, "a", encoding="utf-8").write(line + "\n")
    except OSError:
        pass


def connect():
    con = sqlite3.connect(DB)
    con.execute("PRAGMA journal_mode=WAL")
    for ddl in (
        "DROP TABLE IF EXISTS guids", "DROP TABLE IF EXISTS refs",
        "DROP TABLE IF EXISTS prefabs", "DROP TABLE IF EXISTS components",
        "DROP TABLE IF EXISTS classes"):
        con.execute(ddl)
    con.execute("CREATE TABLE guids(guid TEXT PRIMARY KEY, path TEXT, registered INTEGER)")
    con.execute("CREATE TABLE refs(src TEXT, dst_guid TEXT, dst_path TEXT)")
    con.execute("CREATE TABLE prefabs(path TEXT, entity_class TEXT, parent_guid TEXT, parent_path TEXT)")
    con.execute("CREATE TABLE components(prefab TEXT, comp TEXT)")
    con.execute("CREATE TABLE classes(name TEXT, parent TEXT, file TEXT, modifiers TEXT)")
    return con


def rel(p):
    return os.path.relpath(p, EXTRACTED).replace("\\", "/")


def registered_guids():
    """{GUID: path}. Some configs exist in the engine and in the game with the same GUID, the game wins."""
    message = db_paths.missing_database(db_paths.FILE_INDEX)
    if message:
        raise SystemExit(message)
    con = sqlite3.connect(db_paths.FILE_INDEX)
    try:
        return dict(con.execute("SELECT guid, path FROM resources ORDER BY addon='ArmaReforger'"))
    finally:
        con.close()


def main():
    db_paths.require_extracted()
    registered = registered_guids()
    open(LOG, "w").close()
    con = connect()
    t0 = time.time()
    nfile = nref = nclass = ncomp = npref = 0
    refbuf, prefbuf, compbuf, classbuf = [], [], [], []
    unregistered = {}
    for dp, _dn, fn in os.walk(EXTRACTED):
        for name in fn:
            ext = os.path.splitext(name)[1].lower()
            if ext not in TEXT_EXTS:
                continue
            full = os.path.join(dp, name)
            rpath = rel(full)
            try:
                txt = open(full, "r", encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            nfile += 1
            # references -> guid map + dependency edges
            for m in REF.finditer(txt):
                guid, path = m.group(1).upper(), m.group(2)
                if "/" in path:
                    if guid not in registered:
                        unregistered.setdefault(guid, path)
                    refbuf.append((rpath, guid, registered.get(guid, path))); nref += 1
            if ext == ".et":
                m = HEAD.match(txt)
                entity_class, guid, path = m.groups(default="") if m else ("", "", "")
                guid = guid.upper()
                prefbuf.append((rpath, entity_class, guid, registered.get(guid, path)))
                npref += 1
                for cm in COMP.finditer(txt):
                    compbuf.append((rpath, cm.group(1))); ncomp += 1
            elif ext == ".c":
                for cm in CLASS.finditer(txt):
                    mods = " ".join(cm.group(1).split())
                    classbuf.append((cm.group(2), cm.group(3) or "", rpath, mods)); nclass += 1
            if len(refbuf) > 20000:
                con.executemany("INSERT INTO refs VALUES(?,?,?)", refbuf)
                refbuf.clear(); con.commit()
            if nfile % 5000 == 0:
                log("  %d files | refs=%d prefabs=%d comps=%d classes=%d (%.1f min)"
                    % (nfile, nref, npref, ncomp, nclass, (time.time() - t0) / 60))
    con.executemany("INSERT INTO guids VALUES(?,?,1)", registered.items())
    con.executemany("INSERT INTO guids VALUES(?,?,0)", unregistered.items())
    con.executemany("INSERT INTO refs VALUES(?,?,?)", refbuf)
    con.executemany("INSERT INTO prefabs VALUES(?,?,?,?)", prefbuf)
    con.executemany("INSERT INTO components VALUES(?,?)", compbuf)
    con.executemany("INSERT INTO classes VALUES(?,?,?,?)", classbuf)
    con.commit()
    for ddl in (
        "CREATE INDEX ix_g ON guids(guid)", "CREATE INDEX ix_gp ON guids(path)",
        "CREATE INDEX ix_r ON refs(dst_path)", "CREATE INDEX ix_rs ON refs(src)",
        "CREATE INDEX ix_p ON prefabs(path)", "CREATE INDEX ix_pp ON prefabs(parent_path)",
        "CREATE INDEX ix_c ON classes(name)", "CREATE INDEX ix_cp ON classes(parent)",
        "CREATE INDEX ix_cm ON components(comp)", "CREATE INDEX ix_cmp ON components(prefab)"):
        con.execute(ddl)
    con.commit()
    log("DONE in %.1f min: files=%d guids=%d refs=%d prefabs=%d comps=%d classes=%d -> %s"
        % ((time.time() - t0) / 60, nfile, len(registered) + len(unregistered), nref, npref, ncomp, nclass, DB))
    con.close()


if __name__ == "__main__":
    main()
