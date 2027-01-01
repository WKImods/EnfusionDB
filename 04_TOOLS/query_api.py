"""
query_api.py - EnfusionDB Query API Contract v1 (offline, read-only).

Implements the operations in 00_META/contracts/QUERY_API_CONTRACT.md over the stable
schema in INDEX_SCHEMA.md. Every response uses the common envelope and labels records
`source = "vanilla"` (observed) or `"inferred"` (recommendation). Parameterized queries
only; never scans addon/community locations.

Ops: stats, search, get_object, resolve_guid, dependencies, inheritance,
     component_usage, find_similar_prefabs, build_prefab_plan, provenance.
"""
import os, re, sqlite3
import db_paths
import prefab_builder  # same folder; used by find_similar_prefabs / build_prefab_plan

ROOT = db_paths.ROOT
CAT = db_paths.CATALOG
IDX = db_paths.FILE_INDEX
RIG = db_paths.RIG_INDEX
EXP = db_paths.EXPERIMENTAL_INDEX
EXTRACTED = db_paths.EXTRACTED
API_VERSION = "1.0"
MAX_DEPTH_CAP = 12
NODE_CAP = 4000

# ScriptViewer: read-only, local, personal-reference source viewing (like the official
# Workbench Script Editor). Text formats only; never bundled into the distributable.
SOURCE_TEXT_EXTS = (".c", ".conf", ".et", ".emat", ".layout", ".json", ".xml", ".ent_meta")
SOURCE_MAX_BYTES = 1_000_000
SOURCE_NOTICE = ("(c) Bohemia Interactive - Vanilla Arma Reforger content. Shown locally for "
                 "personal, non-commercial modding reference, as the official Enfusion Workbench "
                 "Script Editor (the intended reader) does. Do not redistribute or host it.")


def _safe_extracted(vfs_path, exts=SOURCE_TEXT_EXTS):
    """Resolve a VFS path strictly below the read-only Vanilla extraction root.

    Guards against path traversal and restricts to whitelisted text extensions.
    Returns the absolute path or None.
    """
    rel = (vfs_path or "").replace("\\", "/").strip().lstrip("/")
    if not rel or ".." in rel.split("/"):
        return None
    if exts and not rel.lower().endswith(tuple(exts)):
        return None
    root = os.path.abspath(EXTRACTED)
    full = os.path.abspath(os.path.join(root, *rel.split("/")))
    try:
        if os.path.commonpath((root, full)) != root:
            return None
    except ValueError:
        return None
    return full if os.path.isfile(full) else None

ERR = ("INVALID_INPUT", "NOT_FOUND", "AMBIGUOUS_ID", "DEPTH_LIMIT", "DATA_INTEGRITY", "MODULE_UNAVAILABLE")


class ApiError(Exception):
    def __init__(self, code, message=""):
        assert code in ERR
        self.code = code; self.message = message or code
        super().__init__(self.message)


def _con():
    missing = db_paths.missing_database(CAT, IDX)
    if missing:
        raise ApiError("MODULE_UNAVAILABLE", missing)
    c = sqlite3.connect(CAT)
    c.execute("ATTACH DATABASE ? AS idx", (IDX,))
    c.row_factory = sqlite3.Row
    return c


_DATA_VERSION = None
def data_version(con):
    global _DATA_VERSION
    if _DATA_VERSION is None:
        version = meta(con).get("game_version")
        if not version:
            version = "-".join(str(con.execute("SELECT COUNT(*) FROM " + table).fetchone()[0])
                               for table in ("idx.files", "prefabs", "classes"))
        _DATA_VERSION = "vanilla-" + version
    return _DATA_VERSION


def meta(con):
    """What update_db.py noted about the game and the export. Empty if the index was built by hand."""
    try:
        return dict(con.execute("SELECT key, value FROM meta"))
    except sqlite3.OperationalError:
        return {}


def _env(con, result, warnings=None, observed=True):
    return {"api_version": API_VERSION, "data_version": data_version(con),
            "result": result, "warnings": warnings or [],
            "provenance": {"scope": "official-vanilla", "observed": observed}}


# ---------------- operations ----------------
def op_stats(con, p):
    g = lambda s: con.execute(s).fetchone()[0]
    about = meta(con)
    return _env(con, {
        "game_version": about.get("game_version"), "exported_utc": about.get("exported_utc"),
        "files": g("SELECT COUNT(*) FROM idx.files"), "guids": g("SELECT COUNT(*) FROM guids"),
        "refs": g("SELECT COUNT(*) FROM refs"), "prefabs": g("SELECT COUNT(*) FROM prefabs"),
        "components": g("SELECT COUNT(DISTINCT comp) FROM components_resolved"),
        "classes": g("SELECT COUNT(*) FROM classes"), "tags": g("SELECT COUNT(*) FROM tags")})


def op_search(con, p):
    q = (p.get("query") or "").strip()
    if not q:
        raise ApiError("INVALID_INPUT", "query required")
    like = "%" + q + "%"; limit = min(int(p.get("limit", 40)), 200)
    res = {"prefabs": [], "components": [], "classes": [], "files": []}
    for r in con.execute("SELECT p.path,p.entity_class,p.parent_path,t.importance FROM prefabs p "
                         "LEFT JOIN tags t ON t.kind='prefab' AND t.id=p.path WHERE p.path LIKE ? "
                         "ORDER BY t.score DESC, length(p.path) LIMIT ?", (like, limit)):
        res["prefabs"].append({"id": r["path"], "entity_class": r["entity_class"],
                               "parent": r["parent_path"], "importance": r["importance"], "source": "vanilla"})
    for r in con.execute("SELECT comp, SUM(child=0) uses, SUM(child=0 AND inherited=0) own FROM components_resolved "
                         "WHERE comp LIKE ? GROUP BY comp ORDER BY uses DESC LIMIT ?", (like, limit)):
        res["components"].append({"id": r["comp"], "uses": r["uses"], "own_uses": r["own"], "source": "vanilla"})
    for r in con.execute("SELECT name,parent,file FROM classes WHERE name LIKE ? GROUP BY name,file "
                         "ORDER BY length(name) LIMIT ?", (like, limit)):
        res["classes"].append({"id": r["name"], "parent": r["parent"], "file": r["file"], "source": "vanilla"})
    for r in con.execute("SELECT DISTINCT path, ext FROM idx.files WHERE name LIKE ? AND ext!='.et' "
                         "ORDER BY length(path) LIMIT ?", (like, limit)):
        res["files"].append({"id": r["path"], "ext": r["ext"], "source": "vanilla"})
    return _env(con, res)


def op_resolve_guid(con, p):
    g = (p.get("guid") or "").strip()
    if not g:
        raise ApiError("INVALID_INPUT", "guid required")
    g = g.upper().strip("{}")
    r = con.execute("SELECT path, registered FROM guids WHERE guid=?", (g,)).fetchone()
    if not r:
        raise ApiError("NOT_FOUND", "guid not found")
    result = {"guid": g, "path": r["path"], "registered": bool(r["registered"]), "source": "vanilla"}
    if not r["registered"]:
        return _env(con, result, ["This GUID is not registered in the game. The path is only the text next to it "
                                  "in a file, the resource may not exist."])
    places = [dict(p) for p in con.execute("SELECT addon, path FROM idx.resources WHERE guid=? "
                                           "ORDER BY addon='ArmaReforger' DESC", (g,))]
    result["addon"] = places[0]["addon"]
    others = [place for place in places if place["path"] != r["path"]]
    if others:
        result["also_registered_as"] = others
    return _env(con, result)


def op_provenance(con, p):
    ident = p.get("id") or ""
    fr = con.execute("SELECT addon,path FROM idx.files WHERE path=? LIMIT 1", (ident,)).fetchone()
    if not fr:
        raise ApiError("NOT_FOUND", "resource not in index")
    gr = con.execute("SELECT guid FROM guids WHERE path=? LIMIT 1", (ident,)).fetchone()
    return _env(con, {"id": ident, "addon": fr["addon"],
                      "guid": gr["guid"] if gr else None, "derivation": "observed",
                      "scope": "official-vanilla", "source": "vanilla"})


def _prefab_chain(con, path, up, depth):
    chain, seen, cur = [], set(), path
    while cur and cur not in seen and len(chain) <= depth:
        seen.add(cur)
        r = con.execute("SELECT entity_class,parent_path FROM prefabs WHERE path=?", (cur,)).fetchone()
        if not r:
            break
        chain.append({"id": cur, "entity_class": r["entity_class"], "source": "vanilla"})
        cur = r["parent_path"] if up else None
        if not up:
            break
    return chain


def op_inheritance(con, p):
    typ = p.get("type"); ident = p.get("id"); direction = p.get("direction", "ancestors")
    depth = min(int(p.get("max_depth", MAX_DEPTH_CAP)), MAX_DEPTH_CAP)
    if typ not in ("prefab", "class") or not ident:
        raise ApiError("INVALID_INPUT", "type in {prefab,class} and id required")
    warns = []
    if typ == "prefab":
        if not con.execute("SELECT 1 FROM prefabs WHERE path=? LIMIT 1", (ident,)).fetchone():
            raise ApiError("NOT_FOUND", "prefab not found")
        if direction == "descendants":
            nodes = [{"id": r["path"], "entity_class": r["entity_class"], "source": "vanilla"}
                     for r in con.execute("SELECT path,entity_class FROM prefabs WHERE parent_path=? "
                                          "ORDER BY path LIMIT ?", (ident, NODE_CAP))]
            return _env(con, {"type": typ, "id": ident, "direction": direction, "nodes": nodes})
        chain, seen, cur, d = [], set(), ident, 0
        while cur and cur not in seen and d <= depth:
            seen.add(cur)
            r = con.execute("SELECT entity_class,parent_path FROM prefabs WHERE path=?", (cur,)).fetchone()
            if not r:
                break
            chain.append({"id": cur, "entity_class": r["entity_class"], "source": "vanilla"})
            cur = r["parent_path"]; d += 1
        if cur and d > depth:
            warns.append("DEPTH_LIMIT: chain truncated at max_depth")
        return _env(con, {"type": typ, "id": ident, "direction": "ancestors", "chain": chain}, warns)
    # class
    decls = con.execute("SELECT DISTINCT file FROM classes WHERE name=?", (ident,)).fetchall()
    if not decls:
        raise ApiError("NOT_FOUND", "class not found")
    if len(decls) > 1:
        warns.append("AMBIGUOUS_ID: %d declarations of %s; using declaration order" % (len(decls), ident))
    if direction == "descendants":
        nodes = [{"id": r["name"], "file": r["file"], "source": "vanilla"}
                 for r in con.execute("SELECT DISTINCT name,file FROM classes WHERE parent=? ORDER BY name LIMIT ?",
                                      (ident, NODE_CAP))]
        return _env(con, {"type": typ, "id": ident, "direction": direction, "nodes": nodes}, warns)
    chain, seen, cur, d = [], set(), ident, 0
    while cur and cur not in seen and d <= depth:
        seen.add(cur)
        r = con.execute("SELECT parent,file FROM classes WHERE name=? LIMIT 1", (cur,)).fetchone()
        if not r:
            chain.append({"id": cur, "file": None, "source": "vanilla"}); break
        chain.append({"id": cur, "file": r["file"], "source": "vanilla"})
        cur = r["parent"]; d += 1
    return _env(con, {"type": typ, "id": ident, "direction": "ancestors", "chain": chain}, warns)


def op_dependencies(con, p):
    ident = p.get("id"); direction = p.get("direction", "out")
    transitive = str(p.get("transitive", "false")).lower() in ("1", "true", "yes")
    depth = min(int(p.get("max_depth", 6)), MAX_DEPTH_CAP)
    if not ident:
        raise ApiError("INVALID_INPUT", "id required")
    if direction not in ("out", "in", "both"):
        raise ApiError("INVALID_INPUT", "direction in {out,in,both}")

    def neighbors(node, d):
        out = []
        if d in ("out", "both"):
            for r in con.execute("SELECT DISTINCT dst_path FROM refs WHERE src=? AND dst_path!=''", (node,)):
                out.append((node, r["dst_path"]))
        if d in ("in", "both"):
            for r in con.execute("SELECT DISTINCT src FROM refs WHERE dst_path=?", (node,)):
                out.append((r["src"], node))
        return out

    edges, nodes, warns = [], {ident}, []
    if not transitive:
        for a, b in neighbors(ident, direction):
            edges.append({"src": a, "dst": b}); nodes.add(a); nodes.add(b)
    else:
        frontier, seen, d = {ident}, {ident}, 0
        while frontier and d < depth:
            nxt = set()
            for n in frontier:
                for a, b in neighbors(n, direction):
                    edges.append({"src": a, "dst": b})
                    other = b if n == a else a
                    nodes.add(a); nodes.add(b)
                    if other not in seen:
                        seen.add(other); nxt.add(other)
                    if len(nodes) > NODE_CAP:
                        break
            if len(nodes) > NODE_CAP:
                warns.append("DEPTH_LIMIT: node cap %d reached" % NODE_CAP); break
            frontier = nxt; d += 1
        if frontier and d >= depth:
            warns.append("DEPTH_LIMIT: closure truncated at max_depth %d" % depth)
    # dedup edges
    uniq = {(e["src"], e["dst"]): e for e in edges}
    node_list = [{"id": n, "guid": _guid_of(con, n), "source": "vanilla"} for n in sorted(nodes)]
    return _env(con, {"id": ident, "direction": direction, "transitive": transitive,
                      "nodes": node_list, "edges": list(uniq.values()),
                      "counts": {"nodes": len(node_list), "edges": len(uniq)}}, warns)


def _guid_of(con, path):
    r = con.execute("SELECT guid FROM guids WHERE path=? LIMIT 1", (path,)).fetchone()
    return r["guid"] if r else None


def op_component_usage(con, p):
    comp = p.get("component")
    if not comp:
        raise ApiError("INVALID_INPUT", "component required")
    limit = min(int(p.get("limit", 200)), 1000)
    n = con.execute("SELECT COUNT(*) total, SUM(child=0 AND inherited=0) own, SUM(child=0 AND inherited>0) heirs, "
                    "SUM(child) inside, SUM(child=0 AND disabled) off FROM components_resolved WHERE comp=?", (comp,)).fetchone()
    if not n["total"]:
        raise ApiError("NOT_FOUND", "component not used / unknown")
    prefabs = []
    for r in con.execute("SELECT prefab, inherited, declared_in, child, disabled FROM components_resolved WHERE comp=? "
                         "ORDER BY child, inherited>0, prefab LIMIT ?", (comp, limit)):
        entry = {"id": r["prefab"], "inherited": r["inherited"] > 0}
        if r["inherited"]:
            entry["declared_in"] = r["declared_in"]
        if r["disabled"]:
            entry["disabled"] = True
        if r["child"]:
            entry["child_entity"] = True
        prefabs.append({**entry, "source": "vanilla"})
    cl = con.execute("SELECT parent,file FROM classes WHERE name=? LIMIT 1", (comp,)).fetchone()
    tg = con.execute("SELECT importance,complexity FROM tags WHERE kind='component' AND id=? LIMIT 1", (comp,)).fetchone()
    return _env(con, {"component": comp, "count": n["own"] + n["heirs"], "own_count": n["own"],
                      "inherited_count": n["heirs"], "disabled_count": n["off"], "child_entity_count": n["inside"],
                      "prefabs": prefabs,
                      "class_parent": cl["parent"] if cl else None, "class_file": cl["file"] if cl else None,
                      "importance": tg["importance"] if tg else None,
                      "complexity": tg["complexity"] if tg else None})


def op_component_cooccurrence(con, p):
    """Additive v1 op: components that appear alongside `component` in the same prefabs, own and inherited
    ones alike (the Component Wizard's 'recommended siblings'). Observed vanilla facts."""
    comp = p.get("component")
    if not comp:
        raise ApiError("INVALID_INPUT", "component required")
    total = con.execute("SELECT COUNT(*) FROM components_resolved WHERE comp=? AND child=0", (comp,)).fetchone()[0]
    if total == 0:
        raise ApiError("NOT_FOUND", "component unknown / unused")
    limit = min(int(p.get("limit", 15)), 60)
    rows = con.execute(
        "SELECT comp, COUNT(*) n FROM components_resolved WHERE child=0 AND comp<>? "
        "AND prefab IN (SELECT prefab FROM components_resolved WHERE comp=? AND child=0) "
        "GROUP BY comp ORDER BY n DESC, comp LIMIT ?", (comp, comp, limit)).fetchall()
    sib = [{"component": r["comp"], "together": r["n"], "pct": round(100 * r["n"] / total),
            "source": "vanilla"} for r in rows]
    return _env(con, {"component": comp, "prefab_count": total, "siblings": sib})


def op_get_object(con, p):
    typ = p.get("type"); ident = p.get("id")
    if not typ or not ident:
        raise ApiError("INVALID_INPUT", "type and id required")
    if typ in ("prefab",) or (typ == "file" and ident.lower().endswith(".et")):
        r = con.execute("SELECT entity_class,parent_path FROM prefabs WHERE path=? LIMIT 1", (ident,)).fetchone()
        if not r:
            raise ApiError("NOT_FOUND", "prefab not found")
        comps, own, inherited, disabled, inside = [], [], {}, [], []
        for c in con.execute("SELECT comp, inherited, declared_in, child, disabled FROM components_resolved "
                             "WHERE prefab=? ORDER BY inherited, comp", (ident,)):
            if c["child"]:
                inside.append(c["comp"])
                continue
            comps.append(c["comp"])
            (inherited.setdefault(c["declared_in"], []) if c["inherited"] else own).append(c["comp"])
            if c["disabled"]:
                disabled.append(c["comp"])
        fr = con.execute("SELECT size,addon FROM idx.files WHERE path=? LIMIT 1", (ident,)).fetchone()
        tg = con.execute("SELECT importance,complexity FROM tags WHERE kind='prefab' AND id=? LIMIT 1", (ident,)).fetchone()
        return _env(con, {"type": "prefab", "id": ident, "entity_class": r["entity_class"],
                          "parent": r["parent_path"], "components": sorted(comps), "component_count": len(comps),
                          "own_components": own, "inherited_components": inherited,
                          "disabled_components": disabled, "child_entity_components": inside,
                          "guid": _guid_of(con, ident), "size": fr["size"] if fr else None,
                          "addon": fr["addon"] if fr else None,
                          "importance": tg["importance"] if tg else None,
                          "complexity": tg["complexity"] if tg else None,
                          "multiplayer_safe": "RplComponent" in comps and "RplComponent" not in disabled,
                          "source": "vanilla"})
    if typ == "class":
        decls = con.execute("SELECT name,parent,file,modifiers FROM classes WHERE name=?", (ident,)).fetchall()
        if not decls:
            raise ApiError("NOT_FOUND", "class not found")
        warns = []
        if len(decls) > 1:
            warns.append("AMBIGUOUS_ID: %d declarations; all returned" % len(decls))
        return _env(con, {"type": "class", "id": ident,
                          "declarations": [dict(d) | {"source": "vanilla"} for d in decls]}, warns)
    if typ == "component":
        return op_component_usage(con, {"component": ident, "limit": 200})
    if typ == "file":
        fr = con.execute("SELECT size,addon,ext FROM idx.files WHERE path=? LIMIT 1", (ident,)).fetchone()
        if not fr:
            raise ApiError("NOT_FOUND", "file not found")
        return _env(con, {"type": "file", "id": ident, "ext": fr["ext"], "size": fr["size"],
                          "addon": fr["addon"], "guid": _guid_of(con, ident), "source": "vanilla"})
    raise ApiError("INVALID_INPUT", "unknown type")


def op_find_similar_prefabs(con, p):
    spec = p.get("spec") or p.get("query") or ""
    if not spec:
        raise ApiError("INVALID_INPUT", "spec required")
    limit = min(int(p.get("limit", 8)), 50)
    route = prefab_builder.resolve_route(spec)
    toks = prefab_builder._tokens(spec)
    cands = prefab_builder.candidates(con_raw(), route["pat"])
    def score(r):
        name = os.path.basename(r["path"])
        toks2 = set(prefab_builder._tokens(name))
        return len(toks2 & set(toks)) + (1 if r["path"].lower().endswith("_base.et") else 0)
    ranked = sorted(cands, key=score, reverse=True)[:limit]
    out = [{"id": r["path"], "entity_class": r["entity_class"], "parent": r["parent_path"],
            "score": score(r), "source": "vanilla"} for r in ranked]
    return _env(con, {"spec": spec, "category": route["cat"], "candidates": out})


def con_raw():
    # prefab_builder helpers expect a plain connection to catalog.db
    c = sqlite3.connect(CAT); c.row_factory = sqlite3.Row; return c


def op_build_prefab_plan(con, p):
    spec = p.get("spec") or p.get("query") or ""
    if not spec:
        raise ApiError("INVALID_INPUT", "spec required")
    params = {k: v for k, v in p.items() if k not in ("spec", "query", "op")}
    r = prefab_builder.build(spec, params)
    observed = {
        "closest_prefab": r["closest_prefab"], "base_class": r["base_class"],
        "closest_vanilla_analog": r.get("closest_vanilla_analog"),
        "inherit_from": r["inherit_from"], "inheritance_chain": r["inheritance_chain"],
        "required_components": r["required_components"], "optional_components": r["optional_components"],
        "referenced_resources": r["referenced_resources"]}
    inferred = [n["text"] for n in r["notes"] if n["kind"] == "inferred"]
    manual = [n["text"] for n in r["notes"] if n["kind"] == "manual"]
    # unresolved dependencies: referenced resources of the base that don't resolve to a known path
    unresolved = []
    plan = {
        "spec": spec, "category": r["category"], "confidence": r["confidence"],
        "scoring_factors": {"match_method": r["match_method"], "family_size": r["family_size"],
                            "base_importance": r["base_importance"],
                            **r.get("confidence_breakdown", {})},
        "observed": observed, "inferred": inferred, "manual": manual,
        "candidate_strategies": r.get("candidate_strategies", []),
        "missing_capabilities": r.get("missing_capabilities", []),
        "contradictions": r.get("contradictions", []),
        "bone_memory_plan": r.get("bone_memory_plan", {}),
        "unresolved_dependencies": unresolved,
        "suggested_class_name": r["suggested_class_name"], "suggested_path": r["suggested_path"],
        "folder_structure": r["folder_structure"], "template_et": r["template_et"],
        "source": "inferred"}
    return _env(con, plan, observed=False)


def _rig_con():
    if not os.path.exists(RIG):
        raise ApiError("MODULE_UNAVAILABLE", "rig_index.db has not been built")
    c = sqlite3.connect(RIG); c.row_factory = sqlite3.Row
    return c


def op_rig_search(con, p):
    q = (p.get("query") or p.get("q") or "").strip()
    category = (p.get("category") or "").strip()
    prefab = (p.get("prefab") or "").strip()
    limit = min(int(p.get("limit", 200)), 1000)
    rc = _rig_con()
    where, args = [], []
    if q:
        where.append("(name LIKE ? OR prefab LIKE ? OR model LIKE ?)")
        args += ["%" + q + "%"] * 3
    if category:
        where.append("category=?"); args.append(category)
    if prefab:
        where.append("prefab=?"); args.append(prefab)
    sql = ("SELECT prefab,category,model,name,point_type,field,context,line,"
           "evidence FROM usages")
    if where:
        sql += " WHERE " + " AND ".join(where)
    sql += " ORDER BY name,prefab LIMIT ?"
    args.append(limit)
    rows = [dict(r) | {"source": "vanilla"} for r in rc.execute(sql, args)]
    counts = {"results": len(rows)}
    rc.close()
    return _env(con, {"query": q, "category": category, "prefab": prefab,
                      "usages": rows, "counts": counts,
                      "hierarchy_policy": "Only explicit ET parent/child fields are hierarchy."})


def op_rig_hierarchy(con, p):
    prefab = (p.get("prefab") or p.get("id") or "").strip()
    if not prefab:
        raise ApiError("INVALID_INPUT", "prefab required")
    rc = _rig_con()
    points = [dict(r) | {"source": "vanilla"} for r in rc.execute(
        "SELECT DISTINCT name,point_type,field,context,model,evidence,line "
        "FROM usages WHERE prefab=? ORDER BY point_type,name", (prefab,))]
    edges = [dict(r) | {"source": "vanilla"} for r in rc.execute(
        "SELECT parent_name,child_name,relation,context,evidence FROM edges WHERE prefab=?",
        (prefab,))]
    rc.close()
    if not points:
        raise ApiError("NOT_FOUND", "no local Bone/Memory/Pivot evidence for prefab")
    return _env(con, {"prefab": prefab, "points": points, "edges": edges,
                      "hierarchy_complete": False,
                      "hierarchy_policy": "Explicit ET edges only. The skeleton itself is in the model, which no tool here opens."})


ANIM_EXTS = {".agr", ".asi", ".anm"}
def op_animation_graph(con, p):
    root = (p.get("id") or p.get("prefab") or p.get("path") or "").strip()
    if not root:
        raise ApiError("INVALID_INPUT", "id/path required")
    depth = min(int(p.get("max_depth", 5)), 10)
    nodes, edges, frontier, seen = {root}, [], {root}, {root}
    for _ in range(depth):
        nxt = set()
        for src in frontier:
            for row in con.execute("SELECT DISTINCT dst_path FROM refs WHERE src=? AND dst_path!=''", (src,)):
                dst = row["dst_path"]; ext = os.path.splitext(dst)[1].lower()
                if ext in ANIM_EXTS or dst.lower().endswith(".et"):
                    edges.append({"src": src, "dst": dst, "relation": "references"})
                    nodes.add(dst)
                    if dst not in seen:
                        seen.add(dst); nxt.add(dst)
            if os.path.splitext(src)[1].lower() in ANIM_EXTS:
                for row in con.execute("SELECT DISTINCT src FROM refs WHERE dst_path=? LIMIT 300", (src,)):
                    parent = row["src"]
                    if parent.lower().endswith(".et") or os.path.splitext(parent)[1].lower() in ANIM_EXTS:
                        edges.append({"src": parent, "dst": src, "relation": "referenced_by"})
                        nodes.add(parent)
        frontier = nxt
        if not frontier:
            break
    def kind(path):
        ext = os.path.splitext(path)[1].lower()
        return {".agr": "animation_graph", ".asi": "animation_instance",
                ".anm": "animation_clip", ".et": "prefab"}.get(ext, "resource")
    node_list = [{"id": n, "kind": kind(n), "source": "vanilla"} for n in sorted(nodes)]
    uniq = {(e["src"], e["dst"]): e for e in edges}
    return _env(con, {"root": root, "nodes": node_list, "edges": list(uniq.values()),
                      "counts": {"nodes": len(node_list), "edges": len(uniq),
                                 "agr": sum(n["kind"] == "animation_graph" for n in node_list),
                                 "asi": sum(n["kind"] == "animation_instance" for n in node_list),
                                 "anm": sum(n["kind"] == "animation_clip" for n in node_list)}})


def op_read_source(con, p):
    """Read one Vanilla text/source file for local, read-only viewing.

    Accepts either `file` (VFS path under the extraction root) or `class`
    (a script class name, resolved to its defining .c via the catalog).
    """
    fpath = (p.get("file") or "").strip()
    cls = (p.get("class") or "").strip()
    warns = []
    if not fpath and cls:
        row = con.execute(
            "SELECT file FROM classes WHERE name=? AND file!='' LIMIT 1", (cls,)).fetchone()
        if not row:
            raise ApiError("NOT_FOUND", "class not found or has no source file: %s" % cls)
        fpath = row["file"]
    if not fpath:
        raise ApiError("INVALID_INPUT", "file or class required")
    full = _safe_extracted(fpath)
    if not full:
        raise ApiError("NOT_FOUND", "source not available (unknown, non-text, or outside vanilla extraction)")
    try:
        max_bytes = int(p.get("max_bytes", 200_000))
    except (TypeError, ValueError):
        max_bytes = 200_000
    max_bytes = max(1_000, min(max_bytes, SOURCE_MAX_BYTES))
    size = os.path.getsize(full)
    with open(full, "r", encoding="utf-8", errors="replace") as stream:
        text = stream.read(max_bytes)
    truncated = size > len(text.encode("utf-8", "replace"))
    if truncated:
        warns.append("truncated to %d bytes (full size %d)" % (max_bytes, size))
    ext = os.path.splitext(full)[1].lower()
    lang = {".c": "enforce", ".conf": "enfusion", ".et": "enfusion",
            ".emat": "enfusion", ".layout": "enfusion"}.get(ext, "text")
    guid = _guid_of(con, fpath)
    return _env(con, {
        "file": fpath.replace("\\", "/"), "ext": ext, "syntax": lang,
        "size": size, "line_count": text.count("\n") + 1, "truncated": truncated,
        "guid": guid, "class": cls or None,
        "text": text, "notice": SOURCE_NOTICE, "source": "vanilla",
    }, warns)


_POLICY = os.path.join(ROOT, "00_META", "source_policy.json")


def op_terms(con, p):
    """Bohemia Interactive compliance terms for this local, non-commercial reference DB.

    Single source of truth shared by the app UI and the AI (enfusion_terms). Summarised in
    good faith from BI's published documents; not legal advice. See 00_META/LEGAL/.
    """
    policy = {}
    try:
        import json as _json
        with open(_POLICY, "r", encoding="utf-8") as fh:
            policy = _json.load(fh)
    except (OSError, ValueError):
        policy = {}
    result = {
        "title": "Bohemia Interactive terms — compliance summary (not legal advice)",
        "affiliation_disclaimer": policy.get("disclaimer",
            "This project is not affiliated with or authorized by Bohemia Interactive a.s. "
            "Arma Reforger, Enfusion and related content are property of Bohemia Interactive a.s."),
        "posture": "Local, single-user, non-commercial reference over your own installed game. "
                   "Never redistributes, hosts or sells vanilla content.",
        "key_rules": [
            "Non-commercial only (voluntary donations without counter-value are allowed).",
            "Do not redistribute or publicly host any extracted vanilla files or source.",
            "Do not reverse-engineer/hack to access content; the intended reader is the official Enfusion Workbench.",
            "Own tools are free, even commercially, only without any content, tool or other property of Bohemia Interactive. This project uses both, so: non-commercial only.",
            "Reference vanilla resources as a dependency (GUID/path) instead of copying them.",
            "Do not imply official Bohemia Interactive affiliation.",
        ],
        "allowed": [
            "Read vanilla content you own, locally, for reference.",
            "Build tools, indexes and metadata over your local install for non-commercial modding.",
            "Generate original derivative output that inherits/references vanilla bases.",
            "Depend on vanilla resources by GUID/path in your own mods.",
            "Use the official Workbench and APL sample data as content sources.",
        ],
        "prohibited": [
            "Redistributing or publicly hosting extracted vanilla files or source (the GitHub web version is rejected).",
            "Any commercial use of vanilla content, the tools, or generated output.",
            "Bundling vanilla content into a distributable artifact.",
            "Reverse-engineering/hacking to access content, such as reading .pak archives or decoding compiled files, or distributing such tools.",
            "Implying official Bohemia Interactive affiliation.",
        ],
        "enforced_policy": policy.get("rules", {}),
        "sources": policy.get("sources", [
            "https://store.steampowered.com/eula/1874910_eula_1",
            "https://www.bohemia.net/community/game-content-usage-rules",
            "https://reforger.armaplatform.com/news/eula-faq",
            "https://www.bohemia.net/community/licenses",
        ]),
        "see": "00_META/LEGAL/BI_TERMS.md, 00_META/LEGAL/COMPLIANCE.md",
        "reviewed": policy.get("updated", "2026-08-03"),
        "source": "vanilla",
    }
    return _env(con, result)


# --- WIP / status register (reads the meta docs; read-only, whitelisted) ---
_WIP_REGISTER = os.path.join(ROOT, "00_META", "WIP_REGISTER.md")
_WIP_GAPS = os.path.join(ROOT, "00_META", "DB_GAP_ANALYSIS.md")


def _wip_read(path, limit=80000):
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return fh.read(limit)
    except OSError:
        return ""


def _wip_strip_links(s):
    import re as _re
    return _re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s or "").strip()


def _wip_link_path(s):
    import re as _re
    m = _re.search(r"\]\(([^)]*)\)", s or "")
    return (m.group(1) if m else "").strip()


def _wip_pipe_block(text, heading_sub):
    """All rows of the first markdown pipe-table after a heading containing heading_sub.
    First returned row is the table header; the dashes separator is dropped."""
    out, armed, capturing = [], False, False
    for ln in (text or "").splitlines():
        st = ln.strip()
        if not armed:
            if st.startswith("#") and heading_sub.lower() in st.lower():
                armed = True
            continue
        if st.startswith("|"):
            capturing = True
            cells = [c.strip() for c in st.strip("|").split("|")]
            if cells and all(set(c) <= set("-: ") for c in cells):
                continue  # separator row
            out.append(cells)
        elif capturing:
            break
    return out


def _wip_legend(text):
    import re as _re
    armed, buf = False, []
    for ln in (text or "").splitlines():
        st = ln.strip()
        if not armed:
            if st.startswith("#") and "legend" in st.lower():
                armed = True
            continue
        if st.startswith("#"):
            break
        if st:
            buf.append(st)
    items = []
    for chunk in " ".join(buf).split("·"):
        m = _re.match(r"`([^`]+)`\s*(.*)", chunk.strip())
        if m:
            items.append({"marker": m.group(1).strip(), "meaning": m.group(2).strip()})
    return items


def _wip_numbered_bold(text, heading_sub):
    import re as _re
    armed, out = False, []
    for ln in (text or "").splitlines():
        st = ln.strip()
        if not armed:
            if st.startswith("#") and heading_sub.lower() in st.lower():
                armed = True
            continue
        if st.startswith("## "):
            break
        m = _re.match(r"\d+\.\s+\*\*(.+?)\*\*", st)
        if m:
            out.append(m.group(1).strip().rstrip("."))
    return out


def op_wip(con, p):
    """WIP / status register for this DB: everything vanilla that is work-in-progress,
    experimental, or engine-supported-but-content-empty. Reads 00_META/WIP_REGISTER.md +
    DB_GAP_ANALYSIS.md (read-only) and returns them structured for the UI/AI."""
    reg = _wip_read(_WIP_REGISTER)
    gaps = _wip_read(_WIP_GAPS)
    b = lambda s: (s or "").replace("**", "").strip()

    register = []
    rblock = _wip_pipe_block(reg, "Register")
    for row in (rblock[1:] if len(rblock) > 1 else []):
        c = (row + ["", "", "", ""])[:4]
        register.append({"item": b(c[0]), "state": c[1],
                         "evidence": _wip_strip_links(c[2]),
                         "doc": _wip_strip_links(c[3]), "doc_path": _wip_link_path(c[3])})

    content_wip = []
    cblock = _wip_pipe_block(gaps, "Content that is engine-supported")
    for row in (cblock[1:] if len(cblock) > 1 else []):
        c = (row + ["", "", "", ""])[:4]
        content_wip.append({"area": b(c[0]), "engine": _wip_strip_links(c[1]),
                            "content": _wip_strip_links(c[2]), "status": _wip_strip_links(c[3])})

    result = {
        "title": "WIP / Incomplete Register",
        "intro": ("Everything in vanilla Arma Reforger that is work-in-progress, experimental, or "
                  "engine-supported but content-empty, as discovered during documentation."),
        "updated": (re.search(r"Updated (\d{4}-\d\d-\d\d)", reg) or [None, ""])[1],
        "legend": _wip_legend(reg),
        "register": register,
        "content_wip": content_wip,
        "index_limitations": _wip_numbered_bold(gaps, "Index / catalog limitations"),
        "see": "00_META/WIP_REGISTER.md, 00_META/DB_GAP_ANALYSIS.md",
        "source": "vanilla",
    }
    return _env(con, result)


# --- DB documentation viewer (reads 03_DATABASE markdown; read-only, EN/DE) ---
_DOCS_ROOT = os.path.join(ROOT, "03_DATABASE")


def _safe_doc(rel):
    """Resolve a path under 03_DATABASE to an absolute .md file, or None (no traversal)."""
    rel = (rel or "").replace("\\", "/").lstrip("/")
    if not rel.endswith(".md"):
        return None
    root = os.path.normpath(_DOCS_ROOT)
    full = os.path.normpath(os.path.join(root, rel))
    try:
        if os.path.commonpath([full, root]) != root:
            return None
    except ValueError:
        return None
    return full if os.path.isfile(full) else None


def _doc_title(full):
    try:
        with open(full, "r", encoding="utf-8", errors="replace") as fh:
            for _ in range(25):
                line = fh.readline()
                if not line:
                    break
                s = line.strip()
                if s.startswith("# "):
                    return s[2:].strip()
    except OSError:
        pass
    return os.path.splitext(os.path.basename(full))[0]


def op_docs(con, p):
    """List the DB documentation tree (03_DATABASE *.md), grouped by system. Skips `_archive/` folders."""
    root = os.path.normpath(_DOCS_ROOT)
    items = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d != "_archive"]
        for fn in filenames:
            if not fn.endswith(".md"):
                continue
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, root).replace("\\", "/")
            top = rel.split("/")[0] if "/" in rel else ""
            items.append({"path": rel, "system": top, "title": _doc_title(full),
                          "is_readme": fn.lower() == "readme.md"})
    items.sort(key=lambda x: x["path"].lower())
    return _env(con, {"docs": items, "count": len(items), "source": "vanilla"})


def op_read_doc(con, p):
    """Read one DB documentation file (03_DATABASE *.md). Read-only, traversal-guarded."""
    rel = (p.get("path") or "").strip()
    full = _safe_doc(rel)
    if not full:
        raise ApiError("NOT_FOUND", "doc not found or outside 03_DATABASE: %s" % rel)
    with open(full, "r", encoding="utf-8", errors="replace") as fh:
        text = fh.read(400_000)
    return _env(con, {"path": rel.replace("\\", "/"), "title": _doc_title(full),
                      "text": text, "source": "vanilla"})


def _exp_con():
    """Open the separate experimental_index.db read-only, or None if not built."""
    if not os.path.isfile(EXP):
        return None
    c = sqlite3.connect(EXP)
    c.row_factory = sqlite3.Row
    return c


def _exp_meta(ec):
    return {r["key"]: r["value"] for r in ec.execute("SELECT key,value FROM meta")}


def op_experimental_status(con, p):
    """Status of the (optional, strictly separate) experimental-branch index."""
    ec = _exp_con()
    if ec is None:
        return _env(con, {"available": False,
                          "reason": "No experimental index built. Set ENFUSION_EXPERIMENTAL_ROOT to an "
                                    "extracted experimental install and run build_experimental_index.py."})
    try:
        meta = _exp_meta(ec)
        cnt = lambda tbl: ec.execute("SELECT COUNT(*) FROM %s" % tbl).fetchone()[0]
        result = {
            "available": True,
            "experimental_version": meta.get("experimental_version", "unknown"),
            "built_at": meta.get("built_at"),
            "source_root": meta.get("source_root"),
            "stable_data_version": meta.get("stable_data_version"),
            "new_prefabs_count": cnt("new_prefabs"),
            "new_classes_count": cnt("new_classes"),
            "new_components_count": cnt("new_components"),
            "changed_prefabs_count": cnt("changed_prefabs"),
            "scope": "experimental-branch (separate from stable vanilla DB)",
        }
        return _env(con, result)
    finally:
        ec.close()


def op_experimental_delta(con, p):
    """New/changed prefabs, classes and components in experimental vs stable."""
    ec = _exp_con()
    if ec is None:
        return _env(con, {"available": False, "new_prefabs": [], "new_classes": [],
                          "new_components": [], "changed_prefabs": []})
    try:
        limit = max(1, min(int(p.get("limit", 400) or 400), 4000))
        col = lambda tbl, c="path": [r[0] for r in ec.execute(
            "SELECT %s FROM %s ORDER BY %s LIMIT ?" % (c, tbl, c), (limit,))]
        return _env(con, {
            "available": True,
            "new_prefabs": col("new_prefabs", "path"),
            "new_classes": col("new_classes", "name"),
            "new_components": col("new_components", "comp"),
            "changed_prefabs": col("changed_prefabs", "path"),
        })
    finally:
        ec.close()


OPS = {"stats": op_stats, "search": op_search, "get_object": op_get_object, "resolve_guid": op_resolve_guid,
       "dependencies": op_dependencies, "inheritance": op_inheritance, "component_usage": op_component_usage,
       "find_similar_prefabs": op_find_similar_prefabs, "build_prefab_plan": op_build_prefab_plan,
       "provenance": op_provenance, "component_cooccurrence": op_component_cooccurrence}
OPS.update({"rig_search": op_rig_search, "rig_hierarchy": op_rig_hierarchy})
OPS.update({"animation_graph": op_animation_graph})
OPS.update({"read_source": op_read_source})
OPS.update({"experimental_status": op_experimental_status, "experimental_delta": op_experimental_delta})
OPS.update({"terms": op_terms})
OPS.update({"wip": op_wip})
OPS.update({"docs": op_docs, "read_doc": op_read_doc})


def dispatch(op, params):
    if op not in OPS:
        return {"api_version": API_VERSION, "error": {"code": "MODULE_UNAVAILABLE", "message": "unknown op: %s" % op}}
    try:
        con = _con()
    except ApiError as e:
        return {"api_version": API_VERSION, "error": {"code": e.code, "message": e.message}}
    try:
        return OPS[op](con, params or {})
    except ApiError as e:
        return {"api_version": API_VERSION, "data_version": data_version(con),
                "error": {"code": e.code, "message": e.message},
                "provenance": {"scope": "official-vanilla", "observed": True}}
    except Exception as e:  # noqa: BLE001
        return {"api_version": API_VERSION, "error": {"code": "DATA_INTEGRITY", "message": str(e)[:200]}}
    finally:
        con.close()


if __name__ == "__main__":
    import json, sys
    op = sys.argv[1] if len(sys.argv) > 1 else "stats"
    params = dict(kv.split("=", 1) for kv in sys.argv[2:] if "=" in kv)
    print(json.dumps(dispatch(op, params), indent=2))
