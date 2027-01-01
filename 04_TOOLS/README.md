# The tools

Every tool works offline and only with official vanilla content. Only what the MCP server answers can leave your computer, because
the AI client decides where it goes: [MCP_README.md](MCP_README.md#source-text).

## Build the database

`update_db.py` builds or updates everything with one command, see [SETUP.md](../SETUP.md). It uses:

| Tool | Purpose |
|---|---|
| `find_game.py` | finds the game and the Arma Reforger Tools through Steam and compares their versions |
| `workbench_export.py`, `export_addon/` | let the official Workbench copy the files |
| `build_file_index.py` | lists every vanilla file with its addon and size, and every registered GUID |
| `build_catalog.py` | GUIDs, references, prefabs, script classes. Needs the file index first |
| `build_components_full.py` | every component of every prefab, own and inherited |
| `build_tags.py` | ratings of importance and complexity |
| `build_rig_index.py` | bones and memory points that the prefabs name |
| `build_ai_memory.py` | the AI catalogs in `02_INDEX/ai_memory_output` |
| `db_integrity_check.py` | checks the finished database and the links of the docs |

Started by hand:

| Tool | Purpose |
|---|---|
| `build_experimental_index.py` | compares the Experimental branch with the database. Needs its extracted files |

## Use the database

| Tool | Purpose |
|---|---|
| `query_api.py` | all queries, used by the app and the MCP server: [contract](../00_META/contracts/QUERY_API_CONTRACT.md) |
| `mcp_server.py` | the same for AI assistants: [MCP_README.md](MCP_README.md) |
| `prefab_builder.py` | description in, recommended prefab out: [PREFAB_BUILDER.md](PREFAB_BUILDER.md) |
| `context_pack.py` | everything an AI assistant needs for one task, as one Markdown text |
| `project_scaffolder.py` | a new, separate Workbench project |

## Check the repo

| Tool | Purpose |
|---|---|
| `compliance_check.py` | checks the rules of [`00_META/LEGAL`](../00_META/LEGAL/COMPLIANCE.md) |
| `verify_repo_clean.py` | fails if git tracks game content or a database |

`db_paths.py` is the single place that knows where the database is: `ENFUSION_DB_ROOT`, otherwise the folder of the repo.

## What a tool may read

- `01_RAW` and `02_INDEX` of the database folder
- the folders of Arma Reforger and Arma Reforger Tools

Never the user's addon or Workshop folders. Never `.pak` archives or compiled files such as `.edds` and `.xob`: their formats belong
to Bohemia Interactive, and the EULA forbids reverse engineering. `compliance_check.py` looks for that. No code and no format description of third parties is part of the tools.

The export addon searches only inside the folders of the addons `core` and `ArmaReforger`. Keep it that way:
`FileIO.FindFiles` with an empty path searches the whole drive.

How the tables look: [`INDEX_SCHEMA.md`](../00_META/contracts/INDEX_SCHEMA.md).
