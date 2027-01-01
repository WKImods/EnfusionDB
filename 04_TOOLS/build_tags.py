"""
build_tags.py - derive Importance + Modding-Complexity tags for prefabs, script classes
and components from real connectivity in catalog.db. Writes a `tags` table.

Importance  = practical relevance, from how heavily an object is used/reused:
  score = referenced_by (+ children*2 for prefabs/classes, or prefab-uses for components)
  >=500 Critical · 100-499 Very Important · 30-99 Important · 10-29 Frequently Used
  3-9 Useful · 1-2 Basic · 0 Rarely Used ; name/path ~ test/debug/example -> Experimental
Complexity = Beginner/Intermediate/Advanced/Expert, from inheritance depth + structure
  (component count for prefabs, subclass fan-out/depth for classes).
"""
import re, sqlite3

import db_paths

DB = db_paths.CATALOG
EXP = re.compile(r'(?i)(test|debug|example|sample|playground|_tmp|scripted/test)')


def bucket_importance(score):
    if score >= 500: return "Critical"
    if score >= 100: return "Very Important"
    if score >= 30:  return "Important"
    if score >= 10:  return "Frequently Used"
    if score >= 3:   return "Useful"
    if score >= 1:   return "Basic"
    return "Rarely Used"


def depth_fn(parent_map):
    cache = {}
    def depth(x):
        if x in cache: return cache[x]
        seen, d, cur = set(), 0, x
        while cur in parent_map and parent_map[cur] and cur not in seen and d < 60:
            seen.add(cur); cur = parent_map[cur]; d += 1
        cache[x] = d
        return d
    return depth


def main():
    db_paths.require_catalog()
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS tags")
    con.execute("CREATE TABLE tags(kind TEXT, id TEXT, importance TEXT, complexity TEXT, score INT)")

    refby = dict(con.execute("SELECT dst_path, COUNT(DISTINCT src) FROM refs WHERE dst_path!='' GROUP BY dst_path"))
    # ---- prefabs ----
    pparent = dict(con.execute("SELECT path, parent_path FROM prefabs"))
    children = dict(con.execute("SELECT parent_path, COUNT(*) FROM prefabs WHERE parent_path!='' GROUP BY parent_path"))
    pcomps = dict(con.execute("SELECT prefab, COUNT(*) FROM components GROUP BY prefab"))
    pdepth = depth_fn(pparent)
    rows = []
    for path in pparent:
        sc = refby.get(path, 0) + 2 * children.get(path, 0)
        imp = "Experimental" if EXP.search(path) else bucket_importance(sc)
        d = pdepth(path); nc = pcomps.get(path, 0)
        cx = ("Expert" if d >= 4 or nc >= 12 else "Advanced" if d >= 3 or nc >= 7
              else "Intermediate" if d >= 2 or nc >= 3 else "Beginner")
        rows.append(("prefab", path, imp, cx, sc))
    con.executemany("INSERT INTO tags VALUES('prefab',?,?,?,?)", [(r[1], r[2], r[3], r[4]) for r in rows])

    # ---- classes ----
    cparent = {}
    for name, parent in con.execute("SELECT name, parent FROM classes"):
        cparent.setdefault(name, parent or "")
    csubs = dict(con.execute("SELECT parent, COUNT(*) FROM classes WHERE parent!='' GROUP BY parent"))
    cdepth = depth_fn(cparent)
    crows = []
    for name in cparent:
        sc = refby.get(name, 0) + 2 * csubs.get(name, 0)  # classes rarely path-referenced; subs dominate
        imp = "Experimental" if EXP.search(name) else bucket_importance(sc)
        d = cdepth(name); subs = csubs.get(name, 0)
        cx = ("Expert" if d >= 5 or subs >= 40 else "Advanced" if d >= 3 or subs >= 10
              else "Intermediate" if d >= 2 or subs >= 2 else "Beginner")
        crows.append((name, imp, cx, sc))
    con.executemany("INSERT INTO tags VALUES('class',?,?,?,?)", crows)

    # ---- components ----
    cuses = dict(con.execute("SELECT comp, COUNT(*) FROM components_resolved WHERE child=0 GROUP BY comp"))
    crows2 = []
    for comp, uses in cuses.items():
        imp = "Experimental" if EXP.search(comp) else bucket_importance(uses)
        d = cdepth(comp)
        cx = ("Expert" if d >= 5 else "Advanced" if d >= 3 else "Intermediate" if d >= 1 else "Beginner")
        crows2.append((comp, imp, cx, uses))
    con.executemany("INSERT INTO tags VALUES('component',?,?,?,?)", crows2)

    con.execute("CREATE INDEX ix_tag ON tags(kind, id)")
    con.execute("CREATE INDEX ix_tagimp ON tags(importance)")
    con.commit()
    n = con.execute("SELECT COUNT(*) FROM tags").fetchone()[0]
    print("tags:", n)
    for kind in ("prefab", "class", "component"):
        print("\n==", kind, "importance ==")
        for imp, c in con.execute(
            "SELECT importance, COUNT(*) FROM tags WHERE kind=? GROUP BY importance ORDER BY COUNT(*) DESC", (kind,)):
            print("  %-16s %d" % (imp, c))
    con.close()


if __name__ == "__main__":
    main()
