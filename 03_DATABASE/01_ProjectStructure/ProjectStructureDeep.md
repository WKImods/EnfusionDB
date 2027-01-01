# Project Structure — deep-dive

> How the game (and a mod) is laid out: content ships in **paks** that unify into one virtual tree;
> a project is defined by a **`.gproj`** with **modules**; and a recommended folder convention keeps
> tooling and inheritance working.

**Importance:** Important · **Modding complexity:** Beginner · **Status:** ✅ complete
**Scale in 1.9.0.42:** **224,481** files across **17** paks. **Verified from:** `file_index.db`.

---

## 1. Paks → one virtual tree

Vanilla content is packaged in **17 `.pak`** archives (`addons/{core,data}/…`) that the engine mounts
into a **single virtual filesystem**. Top-level directories by file count:

| Dir | Files | Mostly |
|---|---|---|
| `worlds/` | 113,473 | terrain tiles (`.ntile`/`.ttile`) + world `.ent` |
| `Assets/` | 41,059 | models/materials/textures (`.xob`/`.emat`/`.edds`) |
| `Sounds/` | 20,849 | audio (`.acp`/`.wav`) |
| `Prefabs/` | 16,047 | `.et` prefabs |
| `anims/` | 7,956 | animation (`.anm`/`.agr`/`.asi`) |
| `scripts/` | 6,676 | EnforceScript (`.c`) |
| `UI/` | 5,883 | layouts/imagesets |
| `system/`, `Configs/`, `Particles/`, `PrefabsEditable/`, `PrefabLibrary/` | — | engine/config/FX/editor |

Mods mount **additively** into the same tree. The game also ships `addons/rally` (`RallyDLC.gproj`), a separate addon
that the base project does not load. It is not part of these figures.

## 2. The project file (`.gproj`)

A project (game or addon) is defined by a **`.gproj`** listing its **modules** (where scripts live) and
its resource roots. `ArmaReforger.gproj` is the base game; a mod is its own `.gproj` layered on top.
Scripting only happens inside declared **modules** (BIKI *Scripting Modding*). The Workbench opens a
project via the Resource Manager.

## 3. Recommended data (folder) structure

Bohemia recommends (not enforced) a folder layout so automation plugins parse assets and inheritance
stays tidy: keep an asset's model/material/textures together under `Assets/<Category>/<Name>/`, prefabs
under `Prefabs/<Category>/`, configs alongside, etc. Naming your inherited prefab `Thing_base` and
relocating it to the matching folder is the documented convention (BIKI *Data (file) structure*,
*Weapon/Car/Prop Creation*).

## 4. How a mod is built & shipped

Create an addon project (`.gproj`) → author original assets/prefabs/scripts (inheriting vanilla bases by
reference) → register/rebuild resources in the Workbench → **Publish Project** to the Workshop
(BIKI *Mod Publishing Process*). See [Gameplay Framework](../23_GameplayFramework/GameplayFramework.md)
for the Game Mode Setup plugin.

## 5. Compliance

A mod contains **your** original content and **references** vanilla by GUID/path — it never bundles or
redistributes vanilla files. Non-commercial. See [00_META/LEGAL](../../00_META/LEGAL/BI_TERMS.md).

## 6. Relationships & sources

- **Cross-refs:** [01_ProjectStructure](README.md), [02_ResourceSystem](../02_ResourceSystem/ResourceSystemDeep.md),
  [03_Prefabs](../03_Prefabs/PrefabSystem.md), [06_Scripts](../06_Scripts/ScriptingSystem.md),
  [ARCHITECTURE_OVERVIEW](../ARCHITECTURE_OVERVIEW.md).
- **Sources:** `file_index.db` (verified counts); BIKI *Data Modding Basics*, *Scripting Modding*, *Mod
  Publishing Process*, *Resource Manager: Getting Started*.
