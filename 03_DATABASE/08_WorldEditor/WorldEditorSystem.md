# World Editor System — deep-dive

> The tool and data for building playable worlds: a world (`.ent`, EBIN binary) is **layers of placed
> entities**, populated by **procedural generators** (forest/lake/road/prefab + terrain shaping), with
> content marked **editable** so Game Master and the in-game editor can manipulate it, and reusable
> **compositions** of slotted prefabs.

**Importance:** Very Important · **Modding complexity:** Advanced→Expert · **Status:** ✅ complete
**Scale in 1.9.0.42:** `.ent` **103** worlds. **Usage in 1.9.0.42 (prefabs that have it, inherited included):**
`SCR_EditableEntityComponent` **1,930**, `SCR_SlotCompositionComponent` **1,500**, `SCR_ResourceGenerator`
**589**. **Verified from:** class hierarchy; BIKI *World Editor* / *Editable Entities* / *Composition
Configuration*.

---

## 1. Worlds & layers

A **world** is a `.ent` file (**EBIN** binary — not the text `.et` prefab format). It is organised into
**layers** of placed entity instances (terrain, buildings, props, spawn points, game-mode entities). The
World Editor edits `.ent`; entities reference prefabs (`.et`) by GUID/path. `GenericWorldEntity` is the
world root; terrain is a `GenericTerrainEntity` inside it (see [Terrain](../09_Terrain/TerrainSystem.md)).

## 2. Generators (procedural placement + terrain shaping)

`GeneratorBaseEntity <- GenericEntity` / `SCR_GeneratorBaseEntity`:
- **Area generators** (`SCR_AreaGeneratorBaseEntity`): `ForestGeneratorEntity` (trees), `LakeGeneratorEntity`
  (water bodies).
- **Line generators:** `RoadGeneratorEntity` (roads), `PrefabGeneratorEntity`
  (`<- SCR_LineTerrainShaperGeneratorBaseEntity` — places prefabs **and** shapes the heightfield along a
  spline), `SCR_LineTerrainShaperGeneratorEntity` (terrain carving for roads/rivers).
- These fill large worlds procedurally instead of manual placement; you draw a spline/area and the
  generator populates + reshapes.

## 3. Editable entities (editor / Game Master)

**`SCR_EditableEntityComponent` (1,930×)** marks an entity as editable in the in-game editor / **Game
Master** (place, move, delete, configure live). Type variants: `SCR_EditableCharacterComponent` (375×),
`SCR_EditableVehicleComponent` (263×), `SCR_EditableCommentComponent` (303×), `SCR_EditableGroupComponent`
(131×), `SCR_EditableSystemComponent` (107×), `SCR_EditableEffectsModuleComponent` (41×). Supported by
**filters** (`SCR_BaseEditableEntityFilter` + current-layer / control-mode / destroyed / compatible-slot /
campaign-building variants) and UI components (`SCR_BaseEditableEntityUIComponent`). Assets are registered
for the editor via `SCR_PlaceableEntitiesRegistry` (BIKI *Editable Entities Configuration*).

## 4. Compositions (reusable slotted groups)

**`SCR_SlotCompositionComponent` (1,500×)** — a **composition** is a prefab that bundles a group of
objects with **slots** (flat/road/size-typed) so it can be placed as a unit and snapped into compatible
positions (e.g. `Checkpoint_S_USSR_01`, `PlayerHub_S_US_01`). Built from `Prefabs/Compositions/Slotted/
CompositionBase.et` (BIKI *Composition Configuration Tutorial*). This is a **world-building placement**
concept — **not** inventory (kept distinct; see [Inventory §7](../18_Inventory/InventoryStorage.md)).

## 5. Conflict resource generators

`SCR_ResourceGenerator` (589×) + `SCR_ResourceGeneratorServicePoint` (252×) + storage policies/actions
(`SCR_ResourceGeneratorStoragePolicy`, `…ActionStore`, `…ActionDropContainers`) implement the **Conflict**
supply/resource economy placed in the world (bases produce/consume supplies).

## 6. Editor tools & workflow

- **Place** prefabs into **layers**; **snap/orient to terrain** (`SCR_SnapToTerrainContextAction`,
  `SCR_OrientToTerrainContextAction`).
- Use **generators** for forests/roads/lakes/terrain shaping.
- Mark content **editable**, register placeable assets for Game Master.
- Set up the game mode via the **Game Mode Setup** plugin ([Gameplay Framework](../23_GameplayFramework/GameplayFramework.md)).
- Save the world `.ent`.

## 7. Relationships & sources

- **Cross-refs:** [08_WorldEditor](README.md), [09_Terrain](../09_Terrain/TerrainSystem.md),
  [03_Prefabs](../03_Prefabs/README.md) (placed instances), [23_GameplayFramework](../23_GameplayFramework/GameplayFramework.md)
  (Game Master, scenarios), [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
- **Sources:** class hierarchy + pak index (local reference); BIKI *World Editor*, *Game Master: Editable
  Entities Configuration*, *Game Master: Composition Configuration Tutorial*, *Scenario Framework Setup*.
