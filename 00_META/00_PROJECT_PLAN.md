# Project Plan

**Goal:** a complete, offline, structured knowledge base of the Enfusion engine in Arma Reforger, built **exclusively**
from official vanilla content, for fast search and reference while modding.

The installed game is **never modified**. Everything the tools write goes into the database folder.

## Scope

In scope, official only: Arma Reforger, Arma Reforger Tools with the Enfusion Workbench, their vanilla files, and the
official Script API docs.

**Strictly excluded:** community mods, Workshop content, third-party assets and scripts, decompiled projects, community
frameworks.

One exception, and it is marked as such: the **practice pages** hold results of the maintainers' own play tests and
measurements. See [the documentation standard](01_DOCUMENTATION_STANDARD.md#practice-pages).

## Sources

| Source | How it gets into the database |
|---|---|
| The game, addons `core` and `ArmaReforger` (1.9.0.42: 224,481 files) | `update_db.py` lets the official Workbench list and copy the files |
| The list of registered resources (99,729 GUIDs) | the same run of the Workbench |
| Official Script API and the Bohemia Interactive wiki | read by people, linked in [`OFFICIAL_SOURCES.md`](../03_DATABASE/OFFICIAL_SOURCES.md) |

Not covered: the addon `RallyDLC`. The base project does not load it, so it is not part of the export.

## Layout of the database folder

```
00_META\           plan, documentation standard, progress log, contracts, LEGAL
01_RAW\extracted\  copied vanilla files, same folders as in the engine: text files and the models
                   that the bone index looks into (everything with --full)
02_INDEX\          catalog.db, file_index.db, rig_index.db, AI catalogs
03_DATABASE\       the documentation, 24 systems
04_TOOLS\          the build, the query API, the MCP server, the checks
05_APP\            the search app
```
`01_RAW` and `02_INDEX` exist only on the computer of the user and never in the repo.

## Two layers

1. **System docs, written by hand:** one folder per system in `03_DATABASE`. They explain concepts, relationships,
   workflows and limits.
2. **Indexes, built by tools:** one row for every file, prefab, class and component with path, GUID, inheritance and
   references. The app and the MCP server search them.

Nobody can write 224,000 pages by hand. The indexes find the object, the docs explain the system.

## How a system gets documented

One system at a time: read real vanilla files, check every claim against the index or the Script API, write it down
in the form of the [documentation standard](01_DOCUMENTATION_STANDARD.md).

## When the game gets an update

1. Run `update_db.py`.
2. Compare the counts and names in `03_DATABASE` with the new database and correct them. Each page says which version its
   numbers are from.
3. Copy the new AI catalogs from `02_INDEX/ai_memory_output` to `03_DATABASE/17_AI/Memory`, only the `.md` files.
4. Write down what changed for modders, like in [`ChangesIn19.md`](../03_DATABASE/24_Misc/ChangesIn19.md).
5. Check the answers in `04_TOOLS/mcp_evals.xml`.

What was done so far: [`02_PROGRESS.md`](02_PROGRESS.md). What is missing: [`DB_GAP_ANALYSIS.md`](DB_GAP_ANALYSIS.md).
