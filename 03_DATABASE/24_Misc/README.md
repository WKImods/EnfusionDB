# 24 — Remaining Systems

> The notable systems that cut across the previous 23 — each is a component/config family in the same
> engine model. Documented here in brief with pointers; all are searchable in the app.

> **Deep-dive subpage:** [Damage & Destruction](DamageDestruction.md) ✅ — damage manager→hit zones→
> data-oriented damage effects (bullet/blast/bleeding/fall) + multiphase destruction. Character hit zones
> real (Health 100, Blood 6000/1350s, Resilience 100/20s, ~16 body parts). `SCR_DestructionMultiPhaseComponent`
> is part of 6,791 prefabs. Server-authoritative.

> **Practice page:** [What Changed in 1.9 for Modders](ChangesIn19.md): healing in the damage history, DLC
> check, removed and new classes.

**Importance:** mixed · **Modding complexity:** mixed · **Depends on:** [05 Components](../05_Components/),
[06 Scripts](../06_Scripts/), [07 Configs](../07_Configs/).

---

## Damage & Destruction
- **`SCR_DamageManagerComponent`** (vehicles/characters) and **`SCR_DestructionMultiPhaseComponent`**
  (props/structures, 6,791 prefabs) model health, hitzones and
  staged destruction. **`SCR_DestructibleBuildingComponent`** handles building damage states.
- Impacts route through the hit **`.gamemat`** for effects/audio ([10](../10_Materials/), [21](../21_Audio/), [22](../22_Effects/)).
- Modding: configure hitzones/phases as data; reuse destruction bases (`DestructibleMultiPhase_Props_Base`, 565 children).

## Actions / Interactions
- **`ActionsManagerComponent`** (4,205 prefabs) exposes context **user actions** at model pivot points
  (open door, get in, use). New interactions = action contexts + a `ScriptComponent` behind them.

## Signals
- **`SignalsManagerComponent`** / `SignalsSourceAccess` turn gameplay values (RPM, speed, fire) into
  named signals that drive **audio** ([21](../21_Audio/)) and **animation** ([13](../13_Animation/)).

## Persistence / Save
- **`Persistence`** component (on `Weapon_Base` etc.) marks state the campaign save system persists
  (positions, inventory, mode progress). Server-side.

## Editor (Game Master) & Editable Entities
- The runtime editor is built on **`SCR_EditableEntityComponent`** (1,930) + `SCR_PreviewEntityComponent`
  (2,275) + editor manager components ([08 World Editor](../08_WorldEditor/)). Game Master places/edits
  entities live; a prefab must be "editable" to appear.

## Factions
- **`SCR_FactionManager`** + `SCR_FactionAffiliationComponent` define sides, loadouts, relations —
  consumed by characters, vehicles, spawning and the game mode ([23](../23_GameplayFramework/)).

## Localization
- Text uses **`#AR-…` keys** resolved per language (`Language/`); runtime EN/DE/…. Every UI/prefab
  display string is a key, not literal text.

## Navmesh / Building Traversal
- **`NavmeshWorldComponent`** (baked `.nmn`) + **`NavmeshCustomLinkComponent`** (1,674 prefabs — doors,
  ladders) + `LadderComponent`/`DoorComponent` enable AI/character traversal ([17 AI](../17_AI/)).

## Arsenal / Loadouts
- **`SCR_ArsenalComponent`** + loadout configs (`Configs/Loadouts/`) supply gear at bases/vehicles;
  the gameplay side of [18 Inventory](../18_Inventory/) + [16 Characters](../16_Characters/).

## Resource / Supply (Conflict)
- **`SCR_ResourceComponent`** models the supply economy used by the Conflict game mode (build/spawn costs).

## Engine internals (catalogued, not moddable content)
- `system/.shadercacheDX12` (4,641 `.pso`/`.vso`/`.cso`) — compiled shaders; `WBData/`, `backend/` — workbench/engine
  glue. Present in the index for completeness; not authored content.

## How to go deeper
Every system above is a component/config family. Use the **app**: search the component (e.g.
`SCR_DamageManagerComponent`) → see which prefabs use it, its class hierarchy and defining script; or
open a representative prefab and read its component tree. The **Prefab Builder** assembles these into
starting templates.

---
_Sources: `02_INDEX\catalog.db` (component usage across all families); representative vanilla prefabs
referenced throughout `03_DATABASE`._
