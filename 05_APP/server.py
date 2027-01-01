"""
Enfusion Vanilla Database - offline search app (backend).

Stdlib-only (http.server + sqlite3) so it packages to a single .exe with no deps.
Serves index.html + a JSON API over the catalog (02_INDEX/catalog.db) and the file
index (02_INDEX/file_index.db). 100% offline.

Run:  python server.py         then open http://127.0.0.1:8765
"""
import http.server, socketserver, sqlite3, json, os, sys, urllib.parse, webbrowser, threading, re
from functools import lru_cache

# --- path setup (works both as a script and as a PyInstaller --onefile .exe) ---
FROZEN = getattr(sys, "frozen", False)
EXE_DIR = os.path.dirname(sys.executable) if FROZEN else os.path.dirname(os.path.abspath(__file__))
APP = getattr(sys, "_MEIPASS", EXE_DIR)   # bundled index.html lives here when frozen
sys.path.insert(0, os.path.join(os.path.dirname(EXE_DIR), "04_TOOLS"))
import db_paths

ROOT = db_paths.ROOT
CAT = db_paths.CATALOG
IDX = db_paths.FILE_INDEX
SOURCE_POLICY = os.path.join(ROOT, "00_META", "source_policy.json")
EXTRACTED = db_paths.EXTRACTED
try:
    import prefab_builder
except Exception:  # noqa: BLE001
    prefab_builder = None
try:
    import query_api            # EnfusionDB Query API Contract v1
except Exception:  # noqa: BLE001
    query_api = None
try:
    import project_scaffolder
except Exception:  # noqa: BLE001
    project_scaffolder = None
PORT = 8765


def db():
    if os.path.exists(os.path.join(ROOT, "TAINTED.lock")):
        raise RuntimeError("Database locked: non-Vanilla provenance detected")
    if os.path.isfile(SOURCE_POLICY):
        policy = json.loads(open(SOURCE_POLICY, "r", encoding="utf-8").read())
        if policy.get("scope") != "official-vanilla-only":
            raise RuntimeError("Database policy rejected: Vanilla-only scope required")
    missing = db_paths.missing_database(CAT, IDX)
    if missing:
        raise RuntimeError(missing)
    con = sqlite3.connect(CAT)
    con.execute("ATTACH DATABASE ? AS idx", (IDX,))
    con.row_factory = sqlite3.Row
    return con


def stats():
    con = db(); g = lambda s: con.execute(s).fetchone()[0]
    return {"game_version": query_api.meta(con).get("game_version") if query_api else None,
            "files": g("SELECT COUNT(*) FROM idx.files"),
            "guids": g("SELECT COUNT(*) FROM guids"),
            "prefabs": g("SELECT COUNT(*) FROM prefabs"),
            "classes": g("SELECT COUNT(*) FROM classes"),
            "components": g("SELECT COUNT(DISTINCT comp) FROM components_resolved"),
            "refs": g("SELECT COUNT(*) FROM refs")}


def search(q, limit=40, imp=""):
    con = db(); like = "%" + q + "%"; res = {}
    impf = " AND t.importance=?" if imp else ""
    ia = (imp,) if imp else ()
    res["prefabs"] = [dict(r) for r in con.execute(
        "SELECT p.path,p.entity_class,p.parent_path,t.importance,t.complexity FROM prefabs p "
        "LEFT JOIN tags t ON t.kind='prefab' AND t.id=p.path WHERE p.path LIKE ?" + impf +
        " ORDER BY t.score DESC, length(p.path) LIMIT ?", (like, *ia, limit))]
    res["classes"] = [dict(r) for r in con.execute(
        "SELECT c.name,c.parent,c.file,t.importance,t.complexity FROM classes c "
        "LEFT JOIN tags t ON t.kind='class' AND t.id=c.name WHERE c.name LIKE ?" + impf +
        " GROUP BY c.name ORDER BY t.score DESC, length(c.name) LIMIT ?", (like, *ia, limit))]
    res["components"] = [dict(r) for r in con.execute(
        "SELECT c.comp, SUM(c.child=0) uses, t.importance, t.complexity FROM components_resolved c "
        "LEFT JOIN tags t ON t.kind='component' AND t.id=c.comp WHERE c.comp LIKE ?" + impf +
        " GROUP BY c.comp ORDER BY uses DESC LIMIT ?", (like, *ia, limit))]
    res["files"] = [] if imp else [dict(r) for r in con.execute(
        "SELECT DISTINCT path, ext, size FROM idx.files WHERE name LIKE ? AND ext NOT IN ('.et') ORDER BY length(path) LIMIT ?",
        (like, limit))]
    return res


def _tag(con, kind, ident):
    r = con.execute("SELECT importance,complexity,score FROM tags WHERE kind=? AND id=? LIMIT 1", (kind, ident)).fetchone()
    return dict(r) if r else {}


def _chain_prefab(con, path, limit=40):
    chain, seen = [], set()
    p = path
    while p and p not in seen and len(chain) < limit:
        seen.add(p)
        row = con.execute("SELECT entity_class,parent_path FROM prefabs WHERE path=?", (p,)).fetchone()
        if not row:
            break
        chain.append({"path": p, "class": row["entity_class"]})
        p = row["parent_path"]
    return chain


def _chain_class(con, name, limit=40):
    chain, seen = [], set()
    n = name
    while n and n not in seen and len(chain) < limit:
        seen.add(n)
        row = con.execute("SELECT parent,file FROM classes WHERE name=? LIMIT 1", (n,)).fetchone()
        if not row:
            chain.append({"name": n, "file": ""}); break
        chain.append({"name": n, "file": row["file"]})
        n = row["parent"]
    return chain


def _safe_resource_file(vfs_path, required_ext=None):
    """Resolve a VFS path below the read-only Vanilla extraction root."""
    rel = (vfs_path or "").replace("\\", "/").lstrip("/")
    if not rel or ".." in rel.split("/"):
        return None
    if required_ext and not rel.lower().endswith(required_ext):
        return None
    root = os.path.abspath(EXTRACTED)
    full = os.path.abspath(os.path.join(root, *rel.split("/")))
    try:
        if os.path.commonpath((root, full)) != root:
            return None
    except ValueError:
        return None
    return full if os.path.isfile(full) else None


@lru_cache(maxsize=512)
def prefab_preview(vfs_path, entity_class, parent, components):
    """Create a structural, source-backed preview for one official .et prefab.

    Class, parent and components (only those that the prefab declares itself) come from the catalog.
    """
    full = _safe_resource_file(vfs_path, ".et")
    if not full:
        return {"available": False, "reason": "Vanilla prefab source not found"}
    with open(full, "r", encoding="utf-8", errors="replace") as stream:
        text = stream.read(2_000_000)

    lines = text.splitlines()
    resources = [
        {"guid": m.group(1).upper(), "path": m.group(2),
         "ext": os.path.splitext(m.group(2))[1].lower()}
        for m in re.finditer(r'"\{([0-9A-Fa-f]{16})\}([^"]+)"', text)
    ]
    properties = []
    for match in re.finditer(r'^\s*([A-Za-z_]\w*)\s+("[^"\r\n]*"|[-+]?\d+(?:\.\d+)?|true|false)\s*$', text, re.M):
        name, value = match.group(1), match.group(2)
        if name not in ("ID",) and not name.endswith("Component"):
            properties.append({"name": name, "value": value.strip('"')})
        if len(properties) >= 40:
            break

    depth = max_depth = blocks = 0
    for char in re.sub(r'"(?:\\.|[^"\\])*"', '""', text):
        if char == "{":
            depth += 1; blocks += 1; max_depth = max(max_depth, depth)
        elif char == "}":
            depth = max(0, depth - 1)

    ext_counts = {}
    for item in resources:
        key = item["ext"] or "(resource)"
        ext_counts[key] = ext_counts.get(key, 0) + 1

    excerpt_lines = lines[:160]
    truncated = len(lines) > len(excerpt_lines) or len(text) >= 2_000_000
    return {
        "available": True,
        "format": "Enfusion Entity Template (.et)",
        "root_entity": entity_class,
        "parent": {"path": parent} if parent else None,
        "line_count": len(lines),
        "file_size": os.path.getsize(full),
        "block_count": blocks,
        "max_depth": max_depth,
        "components": components,
        "component_count": len(components),
        "properties": properties,
        "property_count": len(re.findall(
            r'^\s*[A-Za-z_]\w*\s+(?:"[^"\r\n]*"|[-+]?\d+(?:\.\d+)?|true|false)\s*$',
            text, re.M)),
        "resources": resources[:80],
        "resource_count": len(resources),
        "resource_types": ext_counts,
        "source_excerpt": "\n".join(excerpt_lines),
        "source_truncated": truncated,
        "provenance": "official-vanilla-extracted"
    }


def detail(typ, ident):
    con = db(); d = {"type": typ, "id": ident}
    if typ == "prefab" or (typ == "file" and ident.lower().endswith(".et")):
        d["type"] = "prefab"
        d["inheritance"] = _chain_prefab(con, ident)
        d["components"] = [dict(r) for r in con.execute(
            "SELECT comp name, inherited, declared_in, child, disabled FROM components_resolved "
            "WHERE prefab=? ORDER BY child, inherited, comp", (ident,))]
        d["children"] = [r["path"] for r in con.execute(
            "SELECT path FROM prefabs WHERE parent_path=? ORDER BY path LIMIT 200", (ident,))]
        d["references"] = [dict(r) for r in con.execute(
            "SELECT DISTINCT dst_path FROM refs WHERE src=? AND dst_path!='' ORDER BY dst_path LIMIT 300", (ident,))]
        d["referenced_by"] = [r["src"] for r in con.execute(
            "SELECT DISTINCT src FROM refs WHERE dst_path=? ORDER BY src LIMIT 300", (ident,))]
        gr = con.execute("SELECT guid FROM guids WHERE path=? LIMIT 1", (ident,)).fetchone()
        d["guid"] = gr["guid"] if gr else None
        fr = con.execute("SELECT size,addon FROM idx.files WHERE path=? LIMIT 1", (ident,)).fetchone()
        if fr:
            d["size"] = fr["size"]; d["addon"] = fr["addon"]
        # --- concept-view extras ---
        er = con.execute("SELECT entity_class,parent_path FROM prefabs WHERE path=? LIMIT 1", (ident,)).fetchone()
        ec = er["entity_class"] if er else None
        d["entity_class"] = ec
        d["parent_path"] = er["parent_path"] if er else ""
        d["class_chain"] = _chain_class(con, ec) if ec else []
        # script overview: files that define the entity class + component classes
        scripts, seenf = [], set()
        for nm, inherited in ([(ec, 0)] if ec else []) + [(c["name"], c["inherited"]) for c in d["components"]]:
            rr = con.execute("SELECT file,modifiers FROM classes WHERE name=? AND file!='' LIMIT 1", (nm,)).fetchone()
            if rr and rr["file"] not in seenf:
                seenf.add(rr["file"])
                scripts.append({"name": nm, "file": rr["file"], "inherited": inherited > 0,
                                "type": "Entity" if nm == ec else "Component"})
        d["scripts"] = scripts
        # resources grouped by type
        grouped = {}
        for rr in con.execute("SELECT DISTINCT dst_path FROM refs WHERE src=? AND dst_path!=''", (ident,)):
            ext = os.path.splitext(rr["dst_path"])[1].lower()
            g = grouped.setdefault(ext, {"count": 0, "items": []})
            g["count"] += 1
            if len(g["items"]) < 8:
                g["items"].append(rr["dst_path"])
        d["resources_grouped"] = grouped
        d["multiplayer_safe"] = any(c["name"] == "RplComponent" and not c["child"] and not c["disabled"]
                                    for c in d["components"])
        models = grouped.get(".xob", {}).get("items", [])
        d["primary_model"] = models[0] if models else None
        d["preview"] = prefab_preview(ident, ec, d["parent_path"],
                                      tuple(c["name"] for c in d["components"] if not c["inherited"] and not c["child"]))
    elif typ == "class":
        d["inheritance"] = _chain_class(con, ident)
        d["subclasses"] = [r["name"] for r in con.execute(
            "SELECT name FROM classes WHERE parent=? ORDER BY name LIMIT 400", (ident,))]
        rows = con.execute("SELECT DISTINCT file,modifiers FROM classes WHERE name=?", (ident,)).fetchall()
        d["defined_in"] = [{"file": r["file"], "modifiers": r["modifiers"]} for r in rows]
    elif typ == "component":
        d["used_by"] = [dict(r) for r in con.execute(
            "SELECT prefab id, inherited, child, disabled FROM components_resolved WHERE comp=? "
            "ORDER BY child, inherited>0, prefab LIMIT 500", (ident,))]
        d["count"], d["own_count"] = con.execute(
            "SELECT COALESCE(SUM(child=0),0), COALESCE(SUM(child=0 AND inherited=0),0) "
            "FROM components_resolved WHERE comp=?", (ident,)).fetchone()
        cl = con.execute("SELECT parent,file FROM classes WHERE name=? LIMIT 1", (ident,)).fetchone()
        if cl:
            d["class_parent"] = cl["parent"]; d["class_file"] = cl["file"]
    elif typ == "file":
        fr = con.execute("SELECT size,addon,ext FROM idx.files WHERE path=? LIMIT 1", (ident,)).fetchone()
        if fr:
            d["size"] = fr["size"]; d["addon"] = fr["addon"]; d["ext"] = fr["ext"]
        gr = con.execute("SELECT guid FROM guids WHERE path=? LIMIT 1", (ident,)).fetchone()
        d["guid"] = gr["guid"] if gr else None
        d["referenced_by"] = [r["src"] for r in con.execute(
            "SELECT DISTINCT src FROM refs WHERE dst_path=? ORDER BY src LIMIT 300", (ident,))]
    if d["type"] in ("prefab", "class", "component"):
        d.update(_tag(con, d["type"], ident))
    return d


def tree(prefix=""):
    con = db()
    if prefix and not prefix.endswith("/"):
        prefix += "/"
    L = len(prefix)
    rows = con.execute(
        "SELECT CASE WHEN instr(substr(path,?),'/')>0 THEN substr(substr(path,?),1,instr(substr(path,?),'/')-1) "
        "ELSE '(file)' END seg, COUNT(*) n FROM idx.files WHERE path LIKE ? GROUP BY seg ORDER BY n DESC LIMIT 400",
        (L + 1, L + 1, L + 1, prefix + "%"))
    dirs = [{"seg": r["seg"], "n": r["n"], "path": prefix + r["seg"]} for r in rows if r["seg"] != "(file)"]
    files = [{"path": r["path"], "ext": r["ext"]} for r in con.execute(
        "SELECT DISTINCT path, ext FROM idx.files WHERE path LIKE ? AND path NOT LIKE ? ORDER BY path LIMIT 300",
        (prefix + "%", prefix + "%/%"))]
    return {"prefix": prefix, "dirs": dirs, "files": files}


def guid_lookup(g):
    con = db()
    r = con.execute("SELECT path FROM guids WHERE guid=? LIMIT 1", (g.upper().strip("{}"),)).fetchone()
    return {"guid": g, "path": r["path"] if r else None}


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=APP, **k)

    def _json(self, obj):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(200); self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body))); self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(u.query)
        p = u.path
        try:
            if p == "/api/stats":
                return self._json(stats())
            if p == "/api/search":
                return self._json(search(qs.get("q", [""])[0], int(qs.get("limit", ["40"])[0]),
                                         qs.get("imp", [""])[0]))
            if p == "/api/detail":
                return self._json(detail(qs.get("type", ["file"])[0], qs.get("id", [""])[0]))
            if p == "/api/tree":
                return self._json(tree(qs.get("path", [""])[0]))
            if p == "/api/guid":
                return self._json(guid_lookup(qs.get("g", [""])[0]))
            if p == "/api/build":
                if not prefab_builder:
                    return self._json({"error": "prefab_builder unavailable"})
                q = qs.get("q", [""])[0]
                params = {k: v[0] for k, v in qs.items() if k != "q" and v and v[0]}
                return self._json(prefab_builder.build(q, params))
            if p == "/api/scaffold":
                if not project_scaffolder:
                    return self._json({"error": "project_scaffolder unavailable"})
                if qs.get("confirm", [""])[0] != "CREATE":
                    return self._json({"error": "explicit confirm=CREATE required"})
                return self._json(project_scaffolder.scaffold(
                    qs.get("name", [""])[0], qs.get("idea", [""])[0],
                    qs.get("prefix", ["MOD_"])[0], qs.get("category", [""])[0]))
            if p.startswith("/api/v1/"):
                op = p[len("/api/v1/"):]
                if not query_api:
                    return self._json({"error": {"code": "MODULE_UNAVAILABLE", "message": "query_api not loaded"}})
                params = {k: v[0] for k, v in qs.items() if v}
                return self._json(query_api.dispatch(op, params))
            if p == "/" or p == "":
                self.path = "/index.html"
        except Exception as e:  # noqa: BLE001
            return self._json({"error": str(e)})
        return super().do_GET()

    def log_message(self, *a):
        pass


def main():
    os.chdir(APP)
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    with socketserver.ThreadingTCPServer(("127.0.0.1", PORT), H) as httpd:
        url = "http://127.0.0.1:%d" % PORT
        print("Enfusion Vanilla DB running at", url, "  (Ctrl+C to stop)")
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
        httpd.serve_forever()


if __name__ == "__main__":
    main()
