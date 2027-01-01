# 08 — World Editor & Worlds

> The Workbench tool for assembling **worlds** (`.ent`) — scenes of placed entity/prefab
> instances, layers, terrain and game-mode setup — plus the editor systems that make prefabs
> placeable and editable (in Workbench and in the in-game Game Master editor).

> **Deep-dive subpage:** [World Editor System](WorldEditorSystem.md) ✅ — worlds `.ent` (EBIN, 103) as
> layers of placed entities; procedural **generators** (forest/lake/road/prefab + terrain-shaper);
> **editable entities** (`SCR_EditableEntityComponent` 1,930×) for Game Master; **compositions**
> (`SCR_SlotCompositionComponent` 1,500×); Conflict resource generators; snap-to-terrain.

**Importance:** Very Important · **Modding complexity:** Beginner→Advanced · **Learning difficulty:** Medium
**Performance impact:** runtime (entity/streaming density) · **Depends on:** [03 Prefabs](../03_Prefabs/),
[09 Terrain](../09_Terrain/) · **Vanilla:** worlds under `worlds/` (113k files incl. terrain tiles).

---

## What it is
A **world** (`.ent`) is a saved scene: a hierarchy of entity **instances** (mostly prefab
references placed at coordinates), organised into **layers**, sitting on a terrain, wired to a
game mode. The **World Editor** is the Workbench module you build it in; the **Game Master /
in-game World editor** lets players place the same editable entities at runtime.

## Why it exists
- Separates **content** (prefabs, [03](../03_Prefabs/)) from **placement** (where instances live).
- Layers + streaming let a large map load only what's near the player.
- The same "editable entity" system powers both authoring and the runtime editor.

## How it works

### World files (`.ent`, EBIN binary)
`.ent` is stored in Enfusion's **binary** container (`EBIN` magic) — not the ascii `.et` grammar.
It still references prefabs by `{GUID}path` and lists component/property names (readable as
strings), but the payload is compiled. A world holds: a root game-mode entity (e.g.
`SCR_BaseGameMode` with managers), placed entity instances with `coords`/`angles`/`m_rnPrefab`
(the prefab reference), trigger/spawn areas, and layer sub-scenes (`SubScene`).

### Editor systems (what makes a prefab placeable)
- **`SCR_EditableEntityComponent`** (on 1,930 vanilla prefabs) — registers an entity with the
  editor: its UI info, category, placement rules. Without it a prefab isn't editor-placeable.
- **`SCR_PreviewEntityComponent`** (2,275) — the ghost preview shown while placing.
- **`PrefabsEditable/`** — editor-facing editable variants; **`PrefabLibrary/`** — the Workbench
  palette that groups prefabs for browsing/placing.
- **`SCR_EditorLinkComponent`**, slot/composition components — grouping and snapping.

### Layers & hierarchy
Worlds are split into **layers** (sub-scenes) so parts stream/toggle independently. The editor
hierarchy mirrors parent/child entity relationships ([04 Entities](../04_Entities/)).

### Generators (`WEGenerators`, `Prefabs/WEGenerators/`)
Spline/shape-driven procedural placement (roads, forests, walls, fences) — `GeneratorBaseEntity`
descendants that spawn many instances from a drawn shape. See the roads/vegetation on any vanilla map.

### Vanilla worlds
`worlds/` ships Arland, Eden (Everon), plus mode/framework worlds (CaptureAndHold, GameMaster,
ScenarioFramework, MainMenuWorld, Showcase, SP/MP, Tests). Terrain heightmap/surface tiles
(`.ntile/.ttile`) live under each world → [09 Terrain](../09_Terrain/).

## Typical modding workflow
1. Create a world in Workbench (new `.ent`), choose/import a terrain.
2. Place prefab instances (from vanilla + your mod) into layers; use generators for roads/forest.
3. Add a game-mode entity + managers; define spawn points, areas, triggers.
4. For runtime editing (Game Master), ensure your prefabs carry `SCR_EditableEntityComponent`.
5. Save; reference the world from a mission/scenario ([23 Gameplay](../23_GameplayFramework/)).

## Engine limitations / notes
- `.ent` is binary — author in Workbench, don't hand-edit; diffs are not text-friendly.
- A prefab missing `SCR_EditableEntityComponent` won't appear in the runtime editor.
- Placement density and per-entity events drive runtime cost; use layers/streaming.
- Worlds reference prefabs by GUID — moving/removing a placed prefab orphans instances.

## Can it be safely modified? / Inheritance preferred?
Build your **own** worlds; don't edit vanilla `.ent`. You may reference/instance any vanilla prefab.

## Real vanilla example
`worlds/CaptureAndHold/CAH_Arland1.ent` — a `SCR_BaseGameMode` world wiring
`SCR_CaptureAndHoldManager`, scoring/debrief components, `SCR_FactionManager`, vehicle spawns and
`SCR_CaptureAndHoldArea` triggers onto the Arland terrain: content (prefabs) + placement + game mode
in one world file.

---
_Sources: extracted `CAH_Arland1.ent`; `worlds/` tree; `02_INDEX\catalog.db` (editor components)._
