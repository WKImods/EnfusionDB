# The MCP server

Lets AI assistants (Claude Code, Codex, Claude Desktop) look things up in the vanilla database instead of guessing:
**26 read-only tools**, official vanilla content only. It uses the same queries as the app (`query_api.py`), the
context packs (`context_pack.py`) and the docs in `03_DATABASE`.

> **Compliance:** local, **non-commercial** reference only. Never redistributes vanilla
> content/source. Call **`enfusion_terms`** for the full Bohemia Interactive rules; see
> `00_META/LEGAL/BI_TERMS.md` + `COMPLIANCE.md`. Not affiliated with Bohemia Interactive a.s.

## Tools

Search and details:

| Tool | Purpose |
|---|---|
| `enfusion_search` | search prefabs, classes, components and files |
| `enfusion_get_object` | everything about one prefab, class, component or file |
| `enfusion_resolve_guid` | GUID to path, and whether the Workbench has it registered |
| `enfusion_dependencies` | what a resource needs, or what needs it |
| `enfusion_inheritance` | parents or children of a prefab or class |
| `enfusion_component_usage` | which prefabs have a component, own or inherited |
| `enfusion_component_cooccurrence` | which components belong together in vanilla |
| `enfusion_read_source` | read one vanilla source file (`.c`, `.conf`, `.et`, `.emat`, `.layout`), size-capped. **Off by default**, see [Source text](#source-text) |
| `enfusion_provenance` | addon, path and GUID that a record comes from |
| `enfusion_stats` | game version and counts |

Plan a prefab:

| Tool | Purpose |
|---|---|
| `enfusion_find_similar_prefabs` | closest vanilla prefabs for a description |
| `enfusion_build_prefab_plan` | recommended base, components, resources, and what is observed, inferred or manual work |
| `enfusion_context_pack` | everything for one task in a single Markdown text |

Bones and animation:

| Tool | Purpose |
|---|---|
| `enfusion_rig_search` | find bones and memory points that vanilla prefabs name |
| `enfusion_rig_hierarchy` | bones and memory points that one prefab names |
| `enfusion_animation_graph` | from the prefab to its animation files |

Docs:

| Tool | Purpose |
|---|---|
| `enfusion_list_docs`, `enfusion_read_doc` | the 24 systems, and any single page |
| `enfusion_docs` | list of all pages, also deep-dives and practice pages |
| `enfusion_wip` | what is unfinished in vanilla, and the limits of this database |
| `enfusion_list_ai_memory`, `enfusion_read_ai_memory` | the AI catalogs: behaviour trees, classes, components |
| `enfusion_search_ai_memory` | search in the AI catalogs |
| `enfusion_terms` | the rules of Bohemia Interactive that apply here |

Experimental branch, empty until its index is built:

| Tool | Purpose |
|---|---|
| `enfusion_experimental_status`, `enfusion_experimental_delta` | whether the index exists, and what is new |

Requires `pip install mcp` and a built database, see [SETUP.md](../SETUP.md). In the examples below replace `D:\\EnfusionDB`
with your folder.

<a name="source-text"></a>
## Source text: what goes to the cloud

The server runs on your computer and opens no connection. But it hands every answer to your AI client, and **Claude, Codex and
most others send it to their provider**. Normally that is names, paths, GUIDs, counts and the docs of this project.

`enfusion_read_source` is different: it returns the text of a vanilla script or config, which is © Bohemia Interactive. So it is
turned off. To turn it on, add this to `env` in the configuration below:
```json
"ENFUSION_DB_SHARE_SOURCE": "1"
```
We found no rule of Bohemia Interactive about AI assistants, neither for nor against it, only the ban on redistributing game files
([BI_TERMS.md](../00_META/LEGAL/BI_TERMS.md)). Whether you turn it on is your decision. The same applies if you let an assistant
read the folder `01_RAW` directly. Without it: the Workbench and the Code Viewer of the app show the files on your own computer.

## Add to Claude Code
`.mcp.json` in your project (or `claude mcp add`):
```json
{
  "mcpServers": {
    "enfusion-vanilla-db": {
      "command": "python",
      "args": ["D:\\EnfusionDB\\04_TOOLS\\mcp_server.py"],
      "env": { "ENFUSION_DB_ROOT": "D:\\EnfusionDB", "PYTHONIOENCODING": "utf-8" }
    }
  }
}
```

## Add to Codex (OpenAI Codex CLI)
`~/.codex/config.toml`:
```toml
[mcp_servers.enfusion-vanilla-db]
command = "python"
args = ["D:\\EnfusionDB\\04_TOOLS\\mcp_server.py"]
env = { ENFUSION_DB_ROOT = "D:\\EnfusionDB", PYTHONIOENCODING = "utf-8" }
```

## Add to Claude Desktop
`claude_desktop_config.json` → same `mcpServers` block as Claude Code above.

## Verify
```
python 04_TOOLS/mcp_server.py     # starts a stdio server (Ctrl+C to stop)
```
A correct client shows 26 `enfusion_*` tools. `mcp_evals.xml` has questions with verified answers for game version 1.9.0.42.

## Notes
- Read-only: serves derived vanilla **metadata**, generated **recommendations/scaffolds** and the docs.
- If it is turned on, `enfusion_read_source` is size-capped, path-traversal-guarded and carries a copyright/provenance notice. Do
  not redistribute the returned text.
- **Experimental branch**: `experimental_status` / `experimental_delta` (Query API) are wired for an
  optional, strictly separate `experimental_index.db` built by `build_experimental_index.py`. Absent
  by default → they report `available:false`. Stable vanilla data is never mixed with experimental.
- `ENFUSION_DB_ROOT` says where the database and the docs are. Without it the server uses the folder of the repo.
