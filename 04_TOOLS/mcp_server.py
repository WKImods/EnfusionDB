"""
mcp_server.py - Enfusion Vanilla Database MCP server (read-only, stdio).

Exposes the local Vanilla Enfusion knowledge base to AI assistants (Claude, Codex) as MCP
tools, so an AI can query prefabs/classes/components, resolve dependencies & inheritance,
get a recommended prefab plan, or pull a one-shot Context Pack for a build task - all from
the local database, official Vanilla only.

The server itself opens no connection. But the AI client gets every answer, and Claude and Codex run in the cloud.
So the source text of vanilla files stays here unless the user sets ENFUSION_DB_SHARE_SOURCE=1.

Wraps query_api.py (Query API Contract v1) + context_pack.py + the 24 system docs.
Run:  python mcp_server.py     (stdio; configured in the AI client's MCP settings)
"""
import os, sys, json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # find query_api/prefab_builder/context_pack
import db_paths
import query_api
import context_pack

from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

DOCS = db_paths.DOCS
# The pages in the docs describe one game version. What build_ai_memory.py made from the own database replaces them.
AI_MEMORY = (os.path.join(DOCS, "17_AI", "Memory"), os.path.join(db_paths.INDEX, "ai_memory_output"))
RO = ToolAnnotations(readOnlyHint=True, idempotentHint=True, openWorldHint=False)

app = MCPServer("enfusion-vanilla-db")


def _q(op, **params):
    return query_api.dispatch(op, params)


@app.tool(description="Corpus & semantic counts (files, prefabs, classes, components, refs, guids, tags).", annotations=RO)
def enfusion_stats() -> dict:
    return _q("stats")


@app.tool(description="Typed global search across vanilla prefabs, script classes, components and files. Returns grouped results tagged source=vanilla.", annotations=RO)
def enfusion_search(query: str, limit: int = 40) -> dict:
    return _q("search", query=query, limit=limit)


@app.tool(description="Normalized detail record for one object. type in {prefab,class,component,file}; id is the path (prefab/file) or name (class/component). Ambiguous class names return all (name,file) declarations. A prefab lists all its components, split into own_components and inherited_components (by the prefab that declares them), plus disabled ones and those on entities inside it.", annotations=RO)
def enfusion_get_object(type: str, id: str) -> dict:
    return _q("get_object", type=type, id=id)


@app.tool(description="Resolve a 16-hex resource GUID to its vanilla virtual path, as the Workbench has it registered. registered=false means the GUID only appears in a reference and the resource may not exist.", annotations=RO)
def enfusion_resolve_guid(guid: str) -> dict:
    return _q("resolve_guid", guid=guid)


@app.tool(description="Dependency closure for a resource. direction in {out,in,both} (out=depends on, in=referenced by); transitive walks the graph up to max_depth. Returns nodes+edges.", annotations=RO)
def enfusion_dependencies(id: str, direction: str = "out", transitive: bool = True, max_depth: int = 6) -> dict:
    return _q("dependencies", id=id, direction=direction, transitive=transitive, max_depth=max_depth)


@app.tool(description="Inheritance for a prefab or script class. type in {prefab,class}; direction in {ancestors,descendants}. Returns the ancestry chain or direct descendants.", annotations=RO)
def enfusion_inheritance(type: str, id: str, direction: str = "ancestors", max_depth: int = 12) -> dict:
    return _q("inheritance", type=type, id=id, direction=direction, max_depth=max_depth)


@app.tool(description="Which vanilla prefabs have a given component, own or inherited, plus its class/importance. Each prefab says whether the component is inherited and from which prefab; own uses come first.", annotations=RO)
def enfusion_component_usage(component: str, limit: int = 200) -> dict:
    return _q("component_usage", component=component, limit=limit)


@app.tool(description="Components that co-occur with the given component in the same prefabs, inherited ones included (recommended 'sibling' components, from real vanilla usage).", annotations=RO)
def enfusion_component_cooccurrence(component: str, limit: int = 15) -> dict:
    return _q("component_cooccurrence", component=component, limit=limit)


@app.tool(description="Score the closest vanilla prefab candidates for a described object (spec = free text, e.g. 'APC' or 'bolt-action sniper').", annotations=RO)
def enfusion_find_similar_prefabs(spec: str, limit: int = 8) -> dict:
    return _q("find_similar_prefabs", spec=spec, limit=limit)


@app.tool(description="Recommended prefab plan for a described object: closest vanilla base to inherit, required/optional components (in_base = the base already has it), resource placeholders, confidence, and the observed/inferred/manual breakdown. Result is source=inferred (a recommendation), grounded in observed vanilla facts.", annotations=RO)
def enfusion_build_prefab_plan(spec: str) -> dict:
    return _q("build_prefab_plan", spec=spec)


@app.tool(description="Provenance for a resource: source addon, GUID, derivation status (official-vanilla).", annotations=RO)
def enfusion_provenance(id: str) -> dict:
    return _q("provenance", id=id)


@app.tool(description="Bohemia Interactive compliance terms for this database (allowed/prohibited/sources/disclaimer). Call this to understand the constraints: local, non-commercial reference only; never redistribute vanilla content/source; the intended content reader is the official Enfusion Workbench. Good-faith summary, not legal advice.", annotations=RO)
def enfusion_terms() -> dict:
    return _q("terms")


@app.tool(description="Read the actual vanilla EnforceScript/config SOURCE of one file for local reference (like the official Workbench Script Editor). Pass class='SCR_Foo' to fetch a script class's .c, or file='scripts/Game/.../X.c' (also .conf/.et/.emat/.layout). Read-only, size-capped (max_bytes<=1000000). Turned off unless the user allows that source text goes to the AI client. Personal use only - do not redistribute the returned text.", annotations=RO)
def enfusion_read_source(file: str = "", cls: str = "", max_bytes: int = 200000) -> dict:
    if os.environ.get("ENFUSION_DB_SHARE_SOURCE") != "1":
        return {"api_version": query_api.API_VERSION, "error": {"code": "TURNED_OFF", "message":
                "Source text of vanilla files is not sent to AI clients. Only the user decides about this: "
                "see 'Source text' in 04_TOOLS/MCP_README.md. The Workbench and the Code Viewer of the app show the file."}}
    return _q("read_source", file=file, **{"class": cls}, max_bytes=max_bytes)


@app.tool(description="ONE-SHOT context bundle for a build task: closest vanilla base + component signature + resource placeholders + vanilla/inferred/manual split + condensed system-doc context + code patterns + next steps, as Markdown. size in {short,medium,full}. Ideal to prime an AI before building.", annotations=RO)
def enfusion_context_pack(task: str, size: str = "medium") -> str:
    return context_pack.build_context_pack(task, size)


@app.tool(description="List the 24 vanilla system documentation topics (number + name).", annotations=RO)
def enfusion_list_docs() -> list:
    out = []
    for d in sorted(os.listdir(DOCS)):
        if os.path.isfile(os.path.join(DOCS, d, "README.md")):
            num, _, name = d.partition("_")
            out.append({"id": d, "number": num, "name": name.replace("_", " ")})
    return out


@app.tool(description="Read a vanilla system doc topic OR a specific doc file (deep, verified). doc = a number ('15'), a folder id ('15_Weapons') or keyword ('weapons') -> that system's README; OR a repo path like '14_Vehicles/TrackedVehicles.md' or 'ARCHITECTURE_OVERVIEW.md' -> that specific deep-dive/subpage. Use enfusion_docs to list every readable file. Returns the Markdown.", annotations=RO)
def enfusion_read_doc(doc: str) -> str:
    d = (doc or "").strip()
    # path mode: a specific doc file anywhere under 03_DATABASE (deep-dives, subpages, top-level)
    if d.endswith(".md") or "/" in d or "\\" in d:
        env = _q("read_doc", path=d.replace("\\", "/"))
        r = env.get("result") if isinstance(env, dict) else None
        if r and r.get("text"):
            return r["text"]
        return "No doc at path '%s'. Use enfusion_docs to list every readable doc." % doc
    # topic mode: number / folder id / keyword -> that system's README (backward compatible)
    dl = d.lower()
    match = None
    for folder in sorted(os.listdir(DOCS)):
        fl = folder.lower()
        num = folder.partition("_")[0]
        if fl == dl or num == dl or (dl and dl in fl):
            if os.path.isfile(os.path.join(DOCS, folder, "README.md")):
                match = folder; break
    if not match:
        return "No system doc matched '%s'. Use enfusion_list_docs (topics) or enfusion_docs (all files)." % doc
    return open(os.path.join(DOCS, match, "README.md"), "r", encoding="utf-8").read()


@app.tool(description="List EVERY readable DB documentation file (system READMEs + all deep-dive subpages + ARCHITECTURE_OVERVIEW + OFFICIAL_SOURCES), each with its repo path, system, title and is_readme flag. Pass a returned path to enfusion_read_doc to read it. Excludes archived process files.", annotations=RO)
def enfusion_docs() -> dict:
    return _q("docs")


@app.tool(description="The DB's WIP / incomplete register: everything in vanilla that is work-in-progress, experimental, or engine-supported-but-content-empty (e.g. Tracked / Fixed-Wing), with the marker legend, the 'engine-supported but content-empty' table, and known index/DB limitations. Verified against catalog.db + the public Script API.", annotations=RO)
def enfusion_wip() -> dict:
    return _q("wip")


@app.tool(description="Search the rig/skeleton index: bones and memory points that vanilla prefabs name. query = a bone/point/keyword (e.g. 'v_wheel', 'barrel_muzzle'); optional prefab to scope, category to filter. Read-only.", annotations=RO)
def enfusion_rig_search(query: str = "", prefab: str = "", category: str = "", limit: int = 20) -> dict:
    return _q("rig_search", query=query, prefab=prefab, category=category, limit=limit)


@app.tool(description="Rig/bone hierarchy for a prefab: the bones and memory points it names, and parent/child edges where the prefab states them. prefab = a prefab path or id.", annotations=RO)
def enfusion_rig_hierarchy(prefab: str) -> dict:
    return _q("rig_hierarchy", prefab=prefab)


@app.tool(description="Animation graph for a prefab: the .et -> .agr -> .asi -> .anm relationships (nodes + edges) from the reference index. prefab = a prefab path or id; max_depth bounds the walk.", annotations=RO)
def enfusion_animation_graph(prefab: str, max_depth: int = 6) -> dict:
    return _q("animation_graph", prefab=prefab, max_depth=max_depth)


@app.tool(description="Status of the optional Experimental-branch index (Experimental Launcher/Workbench content): whether it is built and, if so, its coverage. The stable vanilla index is never affected.", annotations=RO)
def enfusion_experimental_status() -> dict:
    return _q("experimental_status")


@app.tool(description="Delta of the Experimental-branch index vs the stable catalog: new/changed prefabs, classes and components introduced by the Experimental branch (empty if the experimental index is not built).", annotations=RO)
def enfusion_experimental_delta() -> dict:
    return _q("experimental_delta")


def _ai_files() -> dict:
    files = {}
    for folder in AI_MEMORY:
        if os.path.isdir(folder):
            files.update({name: os.path.join(folder, name) for name in os.listdir(folder)
                          if name.lower().endswith((".md", ".json"))})
    return files


@app.tool(description="List the audited official-vanilla AI memory files with sizes. Includes architecture, scripts/classes, components/prefabs, behaviour trees and validation.", annotations=RO)
def enfusion_list_ai_memory() -> list:
    return [{"name": name, "bytes": os.path.getsize(path)} for name, path in sorted(_ai_files().items())]


@app.tool(description="Read a bounded section of one audited AI memory file. Use enfusion_list_ai_memory first. offset/limit are character positions; limit is capped at 100000.", annotations=RO)
def enfusion_read_ai_memory(file: str, offset: int = 0, limit: int = 50000) -> dict:
    safe_name = os.path.basename(file or "")
    if safe_name != file or not safe_name.lower().endswith((".md", ".json")):
        return {"error": "Invalid AI memory filename"}
    path = _ai_files().get(safe_name)
    if not path:
        return {"error": "AI memory file not found"}
    offset = max(0, int(offset))
    limit = max(1, min(int(limit), 100000))
    text = open(path, "r", encoding="utf-8").read()
    return {"file": safe_name, "offset": offset, "returned": len(text[offset:offset + limit]), "total": len(text), "content": text[offset:offset + limit]}


@app.tool(description="Structured search in the audited official-vanilla AI inventory across classes, scripts, components, prefabs and behaviour trees.", annotations=RO)
def enfusion_search_ai_memory(query: str, limit: int = 50) -> dict:
    q = (query or "").strip().lower()
    if not q:
        return {"query": query, "results": []}
    path = _ai_files().get("AI_VANILLA_INDEX.json")
    if not path:
        return {"error": "AI vanilla index not found. update_db.py builds it, see SETUP.md."}
    data = json.load(open(path, "r", encoding="utf-8"))
    limit = max(1, min(int(limit), 200))
    groups = {
        "classes": data.get("classes", []),
        "scripts": data.get("script_files", []),
        "components": data.get("components", []),
        "prefabs": data.get("prefabs", []),
        "behavior_trees": data.get("behavior_trees", []),
    }
    results = []
    for kind, items in groups.items():
        for item in items:
            searchable = json.dumps(item, ensure_ascii=False).lower()
            if q in searchable:
                results.append({"kind": kind, "item": item})
                if len(results) >= limit:
                    return {"query": query, "results": results, "truncated": True}
    return {"query": query, "results": results, "truncated": False}


if __name__ == "__main__":
    app.run(transport="stdio")
