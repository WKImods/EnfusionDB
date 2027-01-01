"""EnfusionDB integrity / completeness self-check (read-only).

Reproducible health report over the indices + docs, analogous to compliance_check.py.
Reports PASS/INFO lines and a final verdict. Nothing here is a corruption unless a PASS
line flips to FAIL — a "characteristic" (resources that are referenced but not shipped) is a
property of the vanilla data, quantified for transparency, not an error.

Run:  python db_integrity_check.py
"""
import os, re, sqlite3, glob, sys

import db_paths

DOCS = db_paths.DOCS

fails = []
def line(status, msg):
    print(f"  {status:<5} {msg}")
    if status == "FAIL":
        fails.append(msg)

print("EnfusionDB integrity / completeness self-check")
print("=" * 62)

missing = db_paths.missing_database(db_paths.CATALOG, db_paths.FILE_INDEX)
if missing:
    sys.exit(missing)
cat = sqlite3.connect(db_paths.CATALOG)
files = sqlite3.connect(db_paths.FILE_INDEX)

# --- index sizes ---
files_idx = files.execute("SELECT COUNT(*) FROM files").fetchone()[0]
prefabs = cat.execute("SELECT COUNT(*) FROM prefabs").fetchone()[0]
classes = cat.execute("SELECT COUNT(*) FROM classes").fetchone()[0]
guids = cat.execute("SELECT COUNT(*) FROM guids").fetchone()[0]
refs = cat.execute("SELECT COUNT(*) FROM refs").fetchone()[0]
line("PASS" if files_idx else "FAIL", f"file index: {files_idx} files")

# --- extracted files against the file index ---
sizes = dict(files.execute("SELECT path, size FROM files"))
wrong = []
for folder, _folders, names in os.walk(db_paths.EXTRACTED):
    for name in names:
        full = os.path.join(folder, name)
        if sizes.get(os.path.relpath(full, db_paths.EXTRACTED).replace("\\", "/")) != os.path.getsize(full):
            wrong.append(os.path.relpath(full, db_paths.EXTRACTED).replace("\\", "/"))
line("PASS" if not wrong else "FAIL", f"extracted files missing in the index or with another size: {len(wrong)} {wrong[:3]}")
line("INFO", f"catalog: {prefabs} prefabs, {classes} classes, {guids} guids, {refs} refs")

# --- 1. dangling GUID references (real integrity) ---
dang = cat.execute("""SELECT COUNT(*) FROM refs r WHERE r.dst_guid!='' AND r.dst_guid IS NOT NULL
                      AND NOT EXISTS (SELECT 1 FROM guids g WHERE g.guid=r.dst_guid)""").fetchone()[0]
line("PASS" if dang == 0 else "FAIL", f"dangling GUID references: {dang} (expect 0)")

# --- 2. GUIDs as the Workbench has them registered ---
registered = cat.execute("SELECT COUNT(*) FROM guids WHERE registered=1").fetchone()[0]
line("PASS" if registered else "FAIL", f"registered GUIDs: {registered}")
line("INFO", f"characteristic: GUIDs that only appear in references, not registered: {guids - registered} "
             "(folders and resources that are not shipped)")

# --- 3. inheritance ---
unknown = cat.execute("""SELECT COUNT(*) FROM prefabs WHERE parent_guid!=''
                         AND parent_path NOT IN (SELECT path FROM prefabs)""").fetchone()[0]
line("PASS" if unknown == 0 else "INFO", f"prefabs whose parent is not part of the database: {unknown}")

if os.path.isdir(DOCS):
    # --- 4. doc internal-link integrity (real) ---
    md = [p for p in glob.glob(os.path.join(DOCS, "**", "*.md"), recursive=True)
          if os.sep + "_archive" + os.sep not in p]
    link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    broken = 0
    for f in md:
        d = os.path.dirname(f)
        for tgt in link_re.findall(open(f, encoding="utf-8", errors="replace").read()):
            t = tgt.split("#")[0].strip()
            if not t or t.startswith(("http://", "https://", "mailto:")):
                continue
            if not (t.endswith(".md") or "/" in t or t.endswith((".py", ".conf", ".et"))):
                continue
            if not os.path.exists(os.path.normpath(os.path.join(d, t))):
                broken += 1
    line("PASS" if broken == 0 else "FAIL", f"broken internal doc links across {len(md)} docs: {broken} (expect 0)")

    # --- 5. every NN_ system folder has a README ---
    sysdirs = [d for d in os.listdir(DOCS) if re.match(r"\d\d_", d) and os.path.isdir(os.path.join(DOCS, d))]
    no_readme = [d for d in sysdirs if not os.path.isfile(os.path.join(DOCS, d, "README.md"))]
    line("PASS" if not no_readme else "FAIL", f"system folders with README: {len(sysdirs)-len(no_readme)}/{len(sysdirs)}")

    # --- 6. no duplicate/stray numeric folders ---
    nums = {}
    for d in sysdirs:
        nums.setdefault(re.match(r"(\d\d)_", d).group(1), []).append(d)
    dupes = {k: v for k, v in nums.items() if len(v) > 1}
    line("PASS" if not dupes else "FAIL", f"duplicate numeric system folders: {dupes or 'none'}")
else:
    line("INFO", "no documentation in this folder, links not checked")

print("=" * 62)
if fails:
    print(f"{len(fails)} CHECK(S) FAILED")
    sys.exit(1)
print("ALL INTEGRITY CHECKS PASSED (INFO lines are quantified vanilla-data characteristics, not errors)")
