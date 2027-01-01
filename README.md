# EnfusionDB: a local knowledge base for vanilla Arma Reforger

A local, **non-commercial** reference for modders: 24 documented systems of **vanilla Arma Reforger** and the
**Enfusion** engine, a search app, an MCP server for AI assistants, and one command that builds the index from
**your own copy of the game**.

The docs are on game version **1.9.0.42**.

> **Not affiliated with or authorized by Bohemia Interactive a.s.** Arma Reforger, Enfusion and all
> related content are © Bohemia Interactive a.s. This is an independent hobby project by modders.

## What you can do with it

| You want to | Do this | You need |
|---|---|---|
| read how a system works | open [`03_DATABASE/`](03_DATABASE/), start with [`ARCHITECTURE_OVERVIEW.md`](03_DATABASE/ARCHITECTURE_OVERVIEW.md) | nothing |
| search prefabs, classes, components and GUIDs, follow inheritance and references | build the database, start the app | the game and the free Arma Reforger Tools |
| let an AI assistant look things up instead of guessing | build the database, add the MCP server | the same, plus `pip install mcp` |

### Build the database and start the app
```bash
python 04_TOOLS/update_db.py       # builds the database, and brings it up to date after a game update
python 05_APP/server.py            # then open http://127.0.0.1:8765
```
The first command needs you at the computer for a moment, because the Workbench asks for permission.
[SETUP.md](SETUP.md) explains that window, all options and the [MCP server](SETUP.md#mcp).

### What leaves your computer

The database, the app and the tools work offline and send nothing anywhere. An **AI assistant** is different: Claude, Codex and
others run in the cloud, so every answer of the MCP server goes to their provider. That is names, paths, GUIDs and the docs of this
project. The source text of vanilla files is not sent unless you turn it on:
[how and why](04_TOOLS/MCP_README.md#source-text).

## The docs

- **24 systems**, from `01_ProjectStructure` to `24_Misc`: a README each, most of them with one or more deep-dives.
- **Practice pages** hold what the vanilla files alone do not show. They come from our own play tests and measurements, and
  every statement says whether it was seen in the game, measured, or read from the files:
  - Clothing: [models and LODs](03_DATABASE/12_Models/ClothingModelsAndLODs.md),
    [materials](03_DATABASE/10_Materials/ClothingMaterials.md),
    [slots](03_DATABASE/16_Characters/ClothingSlots.md),
    [attachment points](03_DATABASE/16_Characters/ClothingAttachmentPoints.md)
  - Inventory: [saved loadouts](03_DATABASE/18_Inventory/SavedLoadouts.md),
    [inventory UI and settings](03_DATABASE/18_Inventory/InventoryUIAndSettings.md)
  - [Automated testing](03_DATABASE/06_Scripts/AutomatedTesting.md)
  - [What changed in 1.9](03_DATABASE/24_Misc/ChangesIn19.md)
- [What is unfinished in vanilla itself](00_META/WIP_REGISTER.md), such as tracked vehicles and planes.
- [What this database does not know](00_META/DB_GAP_ANALYSIS.md).

## What is in this repo and what is not

The repo contains **only original work**. Game files are not part of it, because Bohemia Interactive does not allow
anybody to redistribute them. Everybody builds the database from their own installed game.

| In the repo | Not in the repo, built on your computer |
|---|---|
| the tools in `04_TOOLS/` | `01_RAW/`: files of the game |
| the docs in `03_DATABASE/` and `00_META/` | `02_INDEX/`: the databases |
| the app in `05_APP/` | generated projects, a packaged `EnfusionDB.exe` |

Where a doc shows a few lines of a vanilla file, it is a short quotation to explain it. That content stays
© Bohemia Interactive a.s.

| Folder | Contents |
|---|---|
| `00_META/` | project plan, documentation standard, progress log, gap analysis, register of unfinished content, contracts of the index and the API, `LEGAL/` |
| `03_DATABASE/` | the knowledge base |
| `04_TOOLS/` | `update_db.py` and the single build steps, the query API, the MCP server, the prefab builder, the checks: see its [README](04_TOOLS/README.md) |
| `05_APP/` | the search app, a local server without dependencies: see its [README](05_APP/README.md) |
| `tests/` | tests with a tiny made-up game, no game files needed |

## Credits

Created by [MitoAtGit](https://github.com/MitoAtGit), who wrote the docs, the app and the tools this
project is built on. Continued by [WKImods](https://github.com/WKImods) since game version 1.9.

## License

- Code: MIT, see [LICENSE](LICENSE).
- Documentation: CC BY-NC 4.0, non-commercial use only, see [LICENSE-DOCS.md](LICENSE-DOCS.md).

Neither covers any content of Arma Reforger or Enfusion. Bohemia Interactive allows only non-commercial use of its games and tools.
How the project stays within Bohemia Interactive's terms: [`00_META/LEGAL/`](00_META/LEGAL/).
