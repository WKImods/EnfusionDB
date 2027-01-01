# Prefab System — deep-dive

> How content is authored and reused: a **prefab** (`.et`) is an entity template you build by
> **inheriting** a base and overriding only what differs. Nearly all content is inheritance — a few
> entity classes explode into thousands of prefabs through composition.

**Importance:** Critical · **Modding complexity:** Beginner → Advanced · **Status:** ✅ complete
**Scale in 1.9.0.42:** **19,573** prefabs; **18,830 inherit** a parent (**96.2%**); only **743 roots**;
just **166 distinct entity classes**; **112** `.ct` component templates. **Verified from:** `catalog.db`.

---

## 1. The composition headline

**166 entity classes → 19,573 prefabs.** Enfusion favours **composition over subclassing**: instead of
new C++/script classes, you make new *things* by **inheriting a prefab** and changing components/config.
96.2% of prefabs inherit — only 743 are roots. This is the single most important authoring fact.

## 2. `.et` vs `.ct`

- **`.et` (entity template)** — a full entity: a root entity class + hierarchy + components + config
  objects. The file's first line names the class and (if inherited) the base:
  `Vehicle : "{GUID}…/Vehicle_Base.et" { … }`. 19,573 of these.
- **`.ct` (component template)** — a reusable **bundle of components** (no full entity), inherited by
  components inside a prefab (e.g. `VehicleTrackedSimulation … : "{GUID}…VehicleTrackedSimulation_Base.ct"`).
  112 of these.

*(Both names are historical: "entity/component template".)*

## 3. Inheritance & override

- Inherit a base; the child **automatically has** the base's components/values and **overrides only the
  differences**. Override again on a **final instance** placed in a world.
- Example: a specific rifle inherits `Rifle_Base.et` and overrides the model + a few muzzle values; the
  base already carries the weapon/sights/muzzle components.
- Prefer inheritance over building from scratch — you inherit correct wiring and stay update-safe.

## 4. Nested prefabs

Entity prefabs can be **nested recursively** without restriction — complex objects are assembled from
smaller reusable prefabs (a vehicle references wheel/door/part prefabs; a composition references many
object prefabs). See [World Editor compositions](../08_WorldEditor/WorldEditorSystem.md#4-compositions-reusable-slotted-groups).

## 5. References & data

- Prefabs reference resources by **GUID + path** (`"{16-hex}path"`); there are **no separate `.meta`
  files** in the pack. The GUID decides, the path next to it can be outdated.
- **Prefab data** is read via data accessors (prefab/component data) — configuration is separated from
  logic so values are tunable without code (BIKI *Prefab Data*). See
  [Configs](../07_Configs/README.md) and the config-composition pattern.

## 6. What the bulk of prefabs are

Top inherited bases (verified): `DestructibleMultiPhase_Props_Base` (565), `Building_Base` (286),
`DestructibleGlass_Base` (253), `Door_Base` (249), `BuildingRuin_base` (199), `PropDebris_Base` (194),
`BuildingFurniture_base` (178), `BuildingParts_Base` (173), `CompositionBase` (151), `Props_Base` (143).
→ The world is mostly **props, buildings and destructibles** — which is why
`SCR_DestructionMultiPhaseComponent` is part of 6,791 prefabs. In versions before 1.8 the first base
was called `Destructible_Props_Base`.

## 7. Modding workflow

Right-click a base in the Resource Browser → **Inherit** → name it `Thing_base` → relocate to a fitting
folder → open in Prefab Edit Mode → assign model/materials, override values, add components/slots. (BIKI
*Weapon/Car/Prop Creation → Prefab Configuration*.)

## 8. Relationships & sources

- **Cross-refs:** [03_Prefabs](README.md), [04_Entities](../04_Entities/EntityHierarchy.md),
  [05_Components](../05_Components/ComponentSystem.md), [07_Configs](../07_Configs/README.md),
  [02_ResourceSystem](../02_ResourceSystem/README.md), [ARCHITECTURE_OVERVIEW](../ARCHITECTURE_OVERVIEW.md).
- **Sources:** `catalog.db` `prefabs` (verified counts); BIKI *Prefabs Basics*, *Prefab Data*,
  *Weapon/Car/Prop Creation*; public Script API `GenericEntityClass` (`GetPrefabName`/`GetPrefab`).
