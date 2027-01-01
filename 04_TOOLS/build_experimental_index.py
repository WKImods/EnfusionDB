"""
build_experimental_index.py - index the Arma Reforger EXPERIMENTAL branch and diff it
against the stable vanilla catalog.

The stable vanilla DB (catalog.db) is NEVER touched. This tool writes a strictly separate
02_INDEX/experimental_index.db holding only the *delta* (what is new or changed in the
experimental branch versus stable), so experimental content can be explored without ever
contaminating the vanilla knowledge base.

Input (offline, official only):
  ENFUSION_EXPERIMENTAL_ROOT  -> an *extracted* experimental install tree (a folder that
                                 contains scripts/, Prefabs/, ... - the same layout as
                                 01_RAW/extracted).
  ENFUSION_EXPERIMENTAL_VERSION (optional) -> a label, e.g. "1.4.0-exp".

Run:  set ENFUSION_EXPERIMENTAL_ROOT=D:/ReforgerExp/extracted && python build_experimental_index.py

Read-only on both trees. Rerunnable (drops + rebuilds experimental_index.db).
"""
import os, re, sys, time, sqlite3

import db_paths

STABLE_DB = db_paths.CATALOG
EXP_DB = db_paths.EXPERIMENTAL_INDEX

# Same grammar the stable catalog uses, so the diff is apples-to-apples.
REF = re.compile(r'"\{([0-9A-Fa-f]{16})\}([^"]*)"')
PREF = re.compile(r'^\s*(\S+)\s*:\s*"\{([0-9A-Fa-f]{16})\}([^"]*)"\s*\{', re.M)
PREF0 = re.compile(r'^\s*(\w+)\s*\{', re.M)
COMP = re.compile(r'\b(\w*Component)\b\s+"\{[0-9A-Fa-f]{16}\}"')
CLASS = re.compile(
    r'^\s*((?:(?:sealed|modded|private|protected|final)\s+)*)class\s+(\w+)'
    r'\s*(?:<[^>]*>)?\s*(?::\s*(\w+))?', re.M)
TEXT_EXTS = (".et", ".c", ".conf", ".emat", ".layout")


def scan_tree(root):
    """Return (prefab_comps{path:frozenset}, prefab_meta{path:(entity,parent_path)},
    classes{name:file}, components:set)."""
    prefab_comps, prefab_meta, classes, comps = {}, {}, {}, set()
    for dp, _dn, fn in os.walk(root):
        for name in fn:
            ext = os.path.splitext(name)[1].lower()
            if ext not in TEXT_EXTS:
                continue
            full = os.path.join(dp, name)
            rpath = os.path.relpath(full, root).replace("\\", "/")
            try:
                txt = open(full, "r", encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            if ext == ".et":
                m = PREF.search(txt)
                if m:
                    prefab_meta[rpath] = (m.group(1), m.group(3))
                else:
                    m0 = PREF0.search(txt)
                    prefab_meta[rpath] = (m0.group(1) if m0 else "", "")
                cset = set(cm.group(1) for cm in COMP.finditer(txt))
                prefab_comps[rpath] = frozenset(cset)
                comps |= cset
            elif ext == ".c":
                for cm in CLASS.finditer(txt):
                    classes.setdefault(cm.group(2), rpath)
    return prefab_comps, prefab_meta, classes, comps


def load_stable():
    con = sqlite3.connect(STABLE_DB)
    con.row_factory = sqlite3.Row
    prefabs = {r["path"] for r in con.execute("SELECT path FROM prefabs")}
    prefab_comps = {}
    for r in con.execute("SELECT prefab,comp FROM components"):
        prefab_comps.setdefault(r["prefab"], set()).add(r["comp"])
    classes = {r["name"] for r in con.execute("SELECT DISTINCT name FROM classes")}
    comps = {r["comp"] for r in con.execute("SELECT DISTINCT comp FROM components")}
    try:
        f = con.execute("SELECT COUNT(*) FROM prefabs").fetchone()[0]
        c = con.execute("SELECT COUNT(*) FROM classes").fetchone()[0]
        dv = "stable-%d-%d" % (f, c)
    finally:
        con.close()
    return prefabs, prefab_comps, classes, comps, dv


def build(exp_root):
    if not os.path.isdir(exp_root):
        sys.exit("ERROR: ENFUSION_EXPERIMENTAL_ROOT is not a directory: %s" % exp_root)
    if not (os.path.isdir(os.path.join(exp_root, "scripts")) or
            os.path.isdir(os.path.join(exp_root, "Prefabs"))):
        sys.exit("ERROR: %s does not look like an EXTRACTED Reforger tree (no scripts/ or "
                 "Prefabs/). Point ENFUSION_EXPERIMENTAL_ROOT at a folder with the "
                 "extracted files of the experimental version." % exp_root)
    if not os.path.isfile(STABLE_DB):
        sys.exit("ERROR: stable catalog.db missing: %s" % STABLE_DB)

    t0 = time.time()
    print("[exp] scanning experimental tree:", exp_root, flush=True)
    e_pc, e_meta, e_classes, e_comps = scan_tree(exp_root)
    print("[exp]   experimental: %d prefabs, %d classes, %d components"
          % (len(e_pc), len(e_classes), len(e_comps)), flush=True)
    print("[exp] loading stable catalog", flush=True)
    s_prefabs, s_pc, s_classes, s_comps, stable_dv = load_stable()

    new_prefabs = sorted(p for p in e_pc if p not in s_prefabs)
    new_classes = sorted((n, e_classes[n]) for n in e_classes if n not in s_classes)
    new_components = sorted(c for c in e_comps if c not in s_comps)
    changed_prefabs = sorted(
        p for p in e_pc if p in s_prefabs and set(e_pc[p]) != set(s_pc.get(p, set())))
    print("[exp]   delta: +%d prefabs, +%d classes, +%d components, ~%d changed prefabs"
          % (len(new_prefabs), len(new_classes), len(new_components), len(changed_prefabs)), flush=True)

    if os.path.isfile(EXP_DB):
        os.remove(EXP_DB)
    con = sqlite3.connect(EXP_DB)
    con.execute("CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT)")
    con.execute("CREATE TABLE new_prefabs(path TEXT PRIMARY KEY, entity_class TEXT, parent_path TEXT)")
    con.execute("CREATE TABLE new_classes(name TEXT, file TEXT)")
    con.execute("CREATE TABLE new_components(comp TEXT PRIMARY KEY)")
    con.execute("CREATE TABLE changed_prefabs(path TEXT PRIMARY KEY, added TEXT, removed TEXT)")
    con.executemany("INSERT INTO meta VALUES(?,?)", [
        ("experimental_version", os.environ.get("ENFUSION_EXPERIMENTAL_VERSION", "unknown")),
        ("built_at", time.strftime("%Y-%m-%d %H:%M:%S")),
        ("source_root", exp_root),
        ("stable_data_version", stable_dv),
        ("scope", "experimental-branch-delta"),
    ])
    con.executemany("INSERT INTO new_prefabs VALUES(?,?,?)",
                    [(p, e_meta.get(p, ("", ""))[0], e_meta.get(p, ("", ""))[1]) for p in new_prefabs])
    con.executemany("INSERT INTO new_classes VALUES(?,?)", new_classes)
    con.executemany("INSERT INTO new_components VALUES(?)", [(c,) for c in new_components])
    con.executemany("INSERT INTO changed_prefabs VALUES(?,?,?)", [
        (p, ",".join(sorted(set(e_pc[p]) - set(s_pc.get(p, set())))),
         ",".join(sorted(set(s_pc.get(p, set())) - set(e_pc[p])))) for p in changed_prefabs])
    con.commit()
    con.close()
    print("[exp] DONE in %.1fs -> %s" % (time.time() - t0, EXP_DB), flush=True)


if __name__ == "__main__":
    root = os.environ.get("ENFUSION_EXPERIMENTAL_ROOT") or (sys.argv[1] if len(sys.argv) > 1 else "")
    if not root:
        print("No experimental install configured.\n"
              "  Set ENFUSION_EXPERIMENTAL_ROOT to an extracted experimental tree, e.g.:\n"
              "    set ENFUSION_EXPERIMENTAL_ROOT=D:\\ReforgerExp\\extracted\n"
              "    python build_experimental_index.py\n"
              "  (Or pass the path as the first argument.)\n"
              "The stable vanilla DB is never modified; this only builds experimental_index.db.")
        sys.exit(0)
    build(root)
