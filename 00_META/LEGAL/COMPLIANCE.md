# Compliance mapping — how this database stays within Bohemia Interactive's terms

> Companion to **[BI_TERMS.md](BI_TERMS.md)**. Plain-language, good-faith mapping; **not legal
> advice**. Reviewed 2027-01-01.

## Posture in one line

A **local, single-user, non-commercial** reference database over the user's **own** legally
owned Arma Reforger install. It stores **original derived metadata** and generates **original
derivative output**. It **never** redistributes, publishes, hosts, or sells vanilla content.

---

## Per-component mapping

| Component | What it does | Why it's within the rules |
|---|---|---|
| **Index/catalog** (`02_INDEX/*.db`) | Derived metadata (names, GUIDs, relationships, tags) | No vanilla files inside; stays on the user's computer; for non-commercial modding only |
| **Extracted tree** (`01_RAW/extracted`) | Local working copy of vanilla content | Stays **local + personal**; never shipped or hosted; see extraction note below |
| **ScriptViewer / `read_source`** | Shows one vanilla source file, read-only | Mirrors the official **Workbench Script Editor**; local personal reference; size-capped; **no bulk export**; copyright banner |
| **Prefab Builder / Context Pack** | Generates skeletons that **inherit** vanilla bases + docs | Output is **original creation** that *references* vanilla by GUID/path — dependency, not a copy |
| **MCP server** | Serves derived metadata, generated output and the docs to the AI client of the user | Read-only. The client may run in the **cloud** (Claude and Codex do), so vanilla source text is **off by default**. Only the user can turn it on (`ENFUSION_DB_SHARE_SOURCE=1`) |
| **App EXE** (`05_APP/EnfusionDB.exe`) | Standalone offline browser | **Content-free**: bundles only original code + `index.html`; DBs/extraction stay external → sharing the EXE never distributes vanilla content |
| **Experimental tab** | Optional diff vs an experimental install | Same local/non-redistribution posture; strictly separate DB |

---

## Red lines (enforced, not just documented)

1. **No redistribution of extracted content.** → `source_policy.json` sets
   `no_redistribution_of_extracted_content: true`; the app refuses to run if the policy scope isn't
   `official-vanilla-only`; there is **no bulk-export** route; single-file copy only (parity with
   reading in the Workbench).
2. **Content-free distributable.** → the PyInstaller build bundles only `index.html` + original
   `.py`; vanilla content is read from `01_RAW/extracted` at runtime and is **never** packed in.
   Verified by `04_TOOLS/compliance_check.py`.
3. **Non-commercial.** → stated in policy, terms view, and every generated-output notice.
4. **No public hosting.** → the previously-scoped GitHub/`sql.js-httpvfs` web version is **rejected**
   (it would host extracted vanilla content). Documented as not-permissible, not merely paused.
5. **No implied affiliation.** → disclaimer shown in the app and in `source_policy.json`.
6. **No reverse engineering.** → no tool reads `.pak` archives or decodes compiled files such as `.edds` and `.xob`.
   `04_TOOLS/compliance_check.py` looks for such code.
7. **No vanilla source text to cloud services by default.** → `enfusion_read_source` is turned off.

---

## How the content is acquired

Bohemia's rules say *"you may not reverse engineer or hack our games to access the content."* The
**intended** access path is the **official Enfusion Workbench** (Resource Manager / Script Editor),
plus Bohemia's **official APL sample data**.

- Since game version 1.9 the files come from the **official Workbench itself**. `update_db.py` starts it with a small
  addon (`04_TOOLS/export_addon/`) that uses the public script API: `FileIO.FindFiles` lists the files and
  `FileIO.CopyFile` copies them.
- It copies only text files. With `--full` it also copies models, textures, sounds and terrain, but no tool opens them: their
  formats belong to Bohemia Interactive. The Workbench shows them.
- The Workbench asks the user for permission first, in its window "Script Authorization Required". The tools never
  answer or bypass that window.
- No tool reads or unpacks a `.pak` file. Until August 2026 the project used its own `.pak` reader. It was never part of
  this repo, and nothing here needs it any more.
- The copied files stay **local, personal and non-redistributable** working data, whatever the way they were acquired.

---

## Enforcement checklist (`04_TOOLS/compliance_check.py`)

- [ ] `00_META/source_policy.json` exists and `scope == official-vanilla-only`
- [ ] App EXE contains **no** vanilla content (only `index.html` + code)
- [ ] No server route performs bulk export of vanilla files/source
- [ ] No public-hosting / upload configuration present
- [ ] No tool reads `.pak` archives or decodes compiled game files
- [ ] The MCP server sends no vanilla source text by default
- [ ] Terms + disclaimer reachable in the app and via the `terms` API / `enfusion_terms` MCP tool
