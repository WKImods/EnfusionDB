# 01 — Project Structure

> Figures: game version 1.9.0.42, measured with `02_INDEX\file_index.db`.

> How Arma Reforger's vanilla content is organised: the packed `.pak` archives, the
> unified virtual filesystem they form, and the top-level directory tree that every
> system in this database maps back to.

> **Deep-dive subpage:** [Project Structure](ProjectStructureDeep.md) ✅ — 17 paks → one virtual tree
> (224,481 files; top dirs worlds/Assets/Sounds/Prefabs/…); the `.gproj` project + modules; recommended
> folder conventions; how a mod is built/published (additive, references vanilla by GUID).

**Importance:** Critical · **Modding complexity:** Beginner · **Learning difficulty:** Low
**Performance impact:** none (organisational) · **Depends on:** [Resource System](../02_ResourceSystem/)

---

## What it is
The layout of the vanilla game data. All shipping content lives in **17 `.pak` archives**
under the game install's `addons\` folder. At runtime Enfusion **mounts**
every pak into a single **virtual filesystem (VFS)** — a mod, the Workbench and the game
all see one merged tree, regardless of which pak a file physically sits in.

## Why it exists
- **Distribution & patching:** content ships as a few large archives; later updates add
  further `dataNNN.pak` files next to the first ones.
- **The VFS decouples logical paths from physical storage.** A prefab references another
  resource by a stable path/GUID; the engine resolves it across all mounted paks.

## How it works
```
addons\
├── core\   data.pak, shaders-dx12.pak          (engine core: shaders, base resources)
├── data\   data.pak, data001..011.pak,          (all game content)
│           worlds.pak, worlds001..002.pak       (worlds + terrain tiles)
└── rally\  data.pak, data001.pak                (RallyDLC, an addon of its own)
```
Mounting `core` and `data` yields the unified tree documented below. `rally` is a separate addon with
its own project file (`RallyDLC.gproj`). The base game project does not load it, so it is **not** part of
this database. See [Resource System](../02_ResourceSystem/) for GUID resolution.

## Where it lives
- Originals: `…\Arma Reforger\addons\{core,data}\*.pak` (27.3 GB packed, 34.4 GB unpacked).
- Local copy (this DB): `01_RAW\extracted\` holds the **40,784 text files** (`.et`, `.ct`, `.c`, `.conf`,
  `.emat`, `.layout`, `.bt`, 0.1 GB) under their original paths. Models, textures, sounds, animations
  and terrain are listed, not copied.
- File index: `02_INDEX\file_index.db` (every file: path, type, size, addon).

## The top-level tree (vanilla VFS)

| Dir | Files | What it holds | Maps to system |
|---|---:|---|---|
| `worlds` | 113,473 | `.ent` worlds + terrain `.ntile/.ttile` tiles, roads, generators output | [08 World Editor](../08_WorldEditor/), [09 Terrain](../09_Terrain/) |
| `Assets` | 41,059 | art: `.xob` models, `.emat` materials, `.edds` textures — by category | [10–12](../10_Materials/) |
| `Sounds` | 20,849 | `.wav` samples, `.acp` audio configs, banks | [21 Audio](../21_Audio/) |
| `Prefabs` | 16,047 | `.et` entity templates (the gameplay objects) | [03 Prefabs](../03_Prefabs/), [04 Entities](../04_Entities/) |
| `anims` | 7,956 | `.anm` clips, animation graphs, skeletons | [13 Animation](../13_Animation/) |
| `scripts` | 6,676 | EnforceScript `.c` source (gameplay + engine bindings) | [06 Scripts](../06_Scripts/), [05 Components](../05_Components/) |
| `UI` | 5,883 | `.layout`, imagesets, UI textures/materials/fonts | [19 UI](../19_UI/) |
| `system` | 4,778 | shader cache, workbench data, engine textures/materials | engine internals |
| `PrefabsEditable` | 2,131 | editor-facing editable prefab variants | [08 World Editor](../08_WorldEditor/) |
| `PrefabLibrary` | 1,966 | Workbench prefab palette / catalogues | [08 World Editor](../08_WorldEditor/) |
| `Configs` | 1,923 | `.conf` global/system configuration | [07 Configs](../07_Configs/) |
| `Particles` | 774 | `.ptc` particle effects | [22 Effects](../22_Effects/) |
| `Common` | 500 | shared materials, postprocess, textures | [10 Materials](../10_Materials/) |
| `Terrains` | 281 | terrain material/surface definitions | [09 Terrain](../09_Terrain/) |
| `AI` | 119 | AI agent/behaviour resources | [17 AI](../17_AI/) |
| `Missions` | 44 | mission/scenario headers | [23 Gameplay](../23_GameplayFramework/) |
| `Language` | 13 | localization | [19 UI](../19_UI/) |
| `WBData` / `backend` | 9 | workbench + backend glue | engine internals |

## Key sub-structure (grounds later phases)
- **`Prefabs/`** by domain: `Structures` (7,162), `Props` (2,591), `Vehicles` (1,487),
  `Compositions` (826), `Characters` (725), `Weapons` (717), `Vegetation` (626),
  `World` (342), `WEGenerators` (301), `Items` (251), `Systems` (157), `MP` (151).
- **`scripts/`**: `Game` (5,646 — gameplay), `GameLib` (512), `Core` (243 — engine base),
  `WorkbenchGame` (129 — editor tools), `GameCode`, `WorkbenchGameCommon`, `Autotest`.
- **`Assets/`** mirrors Prefabs by domain: `Structures` (20,095), `Props` (7,078),
  `Vehicles` (4,233), `Weapons` (3,449), `Items`, `Vegetation`, `Characters`,
  `_SharedData` (674 — shared meshes/materials), `Decals`, `Rocks`, `Clutter`.
- **`Configs/`**: `System`, `Clutter`, `ResourceTypes`, `Weapons`, `Editor`, `Systems`,
  `Loadouts`, `Destruction`, `Resources`, `WLib`, `Workbench`, `Actions`.
- **`UI/`**: `Textures` (4,257), `layouts` (1,252), `Imagesets` (279), `Materials`,
  `Fonts`, `Styles`.

## Relationship to a mod project
A mod addon mirrors this exact tree (its own `Prefabs/`, `scripts/`, `Assets/`, `Configs/`,
`UI/`…). Because everything mounts into the same VFS, a mod can **inherit from or reference
any vanilla resource by its path/GUID** — the foundation of nearly all Reforger modding.
This is why understanding the vanilla tree first (this project's goal) pays off directly.

## Typical modding workflow
1. Create an addon in Workbench → it gets the same top-level folders.
2. Locate the vanilla resource to build on (search this DB / `02_INDEX`).
3. Duplicate or inherit it into your addon, keeping the analogous path.
4. Reference vanilla resources by GUID; never edit files inside the vanilla paks.

## Engine limitations / notes
- Vanilla paks are **read-only** and additive; you never modify them — you overlay via a mod.
- Filesystem is case-insensitive on Windows: `Configs`/`configs` and `UI`/`ui` merge on
  disk (distinct casings that resolve to the same folder).
- `system/.shadercacheDX12` (4,641 `.pso`/`.vso`/`.cso` files) is compiled GPU shader cache — machine output,
  not authored content; catalogued but not documented as a moddable system.

## Real vanilla example
`Prefabs/Weapons/Rifles/…` (an `.et`) references its model in `Assets/Weapons/…` (`.xob`),
materials in `Assets/…` (`.emat`), and behaviour from `scripts/Game/…` (`.c` components) —
four top-level dirs, one gameplay object, all resolved through the VFS by path/GUID. This
cross-directory wiring is the pattern every subsequent system doc unpacks.

---
_Source: `02_INDEX\file_index.db` (224,481 files) + text files in `01_RAW\extracted`._
