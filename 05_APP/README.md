# The search app

An offline search over the vanilla database: a small local server in Python (nothing to install) and one HTML page.
It answers only your own computer and sends nothing anywhere.

## Start
```bash
python 05_APP/server.py            # then open http://127.0.0.1:8765
```
It needs the database from `update_db.py`, see [SETUP.md](../SETUP.md). If the database is in another folder, set
`ENFUSION_DB_ROOT`.

## What it can do

- **Search** prefabs, script classes, components and files. A GUID with 16 digits leads straight to its resource.
- **Details of a prefab**: all components, own and inherited, with the prefab that each one comes from; parents, resources,
  references in both directions, structure, source text.
- **Categories**: walk through the files of the game like in the Resource Browser.
- **Handbook**: all docs of this project. **WIP / Status**: what is unfinished in vanilla. **Legal / Terms**: the rules of
  Bohemia Interactive.
- **Favorites, notes and recently viewed** stay in your browser.
- English and German, three themes.

| Tool | Purpose |
|---|---|
| Prefab Builder | describe an object, get the closest vanilla base, its components and a `.et` skeleton |
| Dependency Resolver | everything a resource needs, or everything that needs it |
| Inheritance Explorer | parents and children of prefabs and classes |
| Component Wizard | which components belong together in vanilla |
| Script Builder | skeleton of a component, an override or a config class |
| Bone & Memory Explorer | bones and memory points that a prefab names |
| Animation Graph Explorer | from the prefab to its animation files |
| Mod Project Scaffolder | a new, separate Workbench project in `06_GENERATED_PROJECTS` of the database folder |
| Code Viewer | read a vanilla script or config |
| Experimental | differences of the Experimental branch, if its index was built |

## Where the data comes from

| File in `02_INDEX/` | Contents |
|---|---|
| `catalog.db` | GUIDs, references, prefabs, components, classes |
| `file_index.db` | every vanilla file with its addon and size |
| `rig_index.db` | bones and memory points that the prefabs name |

## A standalone .exe

```bash
pip install pyinstaller
05_APP\build_exe.cmd
```
This writes `05_APP\EnfusionDB.exe`. It contains only the app and the tools it needs, no game content. Keep the folder
layout: the `.exe` reads the database, the docs and `00_META` from the folder above `05_APP`.
