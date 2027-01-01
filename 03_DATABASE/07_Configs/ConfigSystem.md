# Config System — deep-dive

> The **data** half of Enfusion: a `.conf` is a serialised **`BaseContainer`** of a config-root class
> (`[BaseContainerProps]`). Configs hold tunable values separated from logic, and are **referenced and
> shared** by many prefabs — the backbone of the config-composition pattern.

**Importance:** Very Important · **Modding complexity:** Beginner → Advanced · **Status:** ✅ complete
**Scale in 1.9.0.42:** **2,654** `.conf` files; **297** classes marked `configRoot: true`. **Verified from:** `catalog.db`,
extracted configs.

---

## 1. What a config is

- A **config-root class** is a script class marked `[BaseContainerProps(configRoot: true)]`; its fields
  carry `[Attribute(...)]` so the Workbench edits them.
- A **`.conf`** file is a **serialised `BaseContainer`** (`BaseContainer <- BaseResourceObject`) of such a
  class — i.e. a saved set of values. Examples: `Engine_UMZ452MI.conf`, `FireMode_Auto.conf`,
  `SCR_ItemAttributeCollection`, `EntityPersistenceConfig`, `SCR_TerrainDefConfig`.

## 2. Config composition (why it matters)

Configs let **behavior (script/component) and data (.conf) live apart**, so one config is **reused** by
many prefabs (one engine config → many vehicles; one fire-mode config → many weapons; one hit-zone config
→ many body parts). This is the pattern documented across every system deep-dive. 160 classes derive from
`ScriptAndConfig` (config-backed logic classes).

## 3. Inheritance & override

Configs **inherit** like prefabs: `SomeClass Name : "{GUID}…/Base.conf" { override values }`. A prefab
either references a `.conf` by GUID or inlines a config object; either way it can override individual
fields. This is how `TrackedVehicle_Base.et` references `Engine.conf`/`Gearbox.conf`/`Wheel.conf` and
tweaks a few values.

## 4. Where configs are used

- **Vehicle sim:** engines/transmissions/suspensions/wheels/differentials (`Prefabs/Vehicles/Core/Configs`).
- **Weapons:** fire modes (`FireModes/*.conf`), hit zones.
- **Items:** `SCR_ItemAttributeCollection` (weight/size/slot type).
- **Systems:** persistence (`Configs/Systems/Persistence/…`), factions (`Configs/Factions/*.conf`),
  editor registries (`Configs/Editor/PlaceableEntities`), game-mode setup, HUD (`Configs/VehicleHUD`).

## 5. Authoring

Create a config in the Resource Browser (Create → Config file → pick the config-root class), or
**Duplicate** an existing one into your addon; edit fields in the Workbench; reference it from a prefab.
(BIKI *Data Modding Basics*.)

## 6. Relationships & sources

- **Cross-refs:** [07_Configs](README.md), [03_Prefabs](../03_Prefabs/PrefabSystem.md),
  [05_Components](../05_Components/ComponentSystem.md), [06_Scripts](../06_Scripts/ScriptingSystem.md)
  (`[BaseContainerProps]`/`[Attribute]`), [ARCHITECTURE_OVERVIEW](../ARCHITECTURE_OVERVIEW.md).
- **Sources:** `catalog.db`, extracted `.conf` files (local reference); BIKI *Data Modding Basics*,
  *Prefab Data*; public Script API `BaseContainer`.
