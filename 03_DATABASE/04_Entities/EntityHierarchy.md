# Entity Hierarchy — deep-dive

> What kinds of "things" exist in the world, and how child things attach to them. Every object is an
> entity in a verified inheritance chain, built from components and connected through **slots** at
> memory points.

**Importance:** Critical · **Modding complexity:** Intermediate → Advanced · **Status:** ✅ complete
**Verified from:** `catalog.db` `classes` (1.9.0.42). **Base:** `GenericEntity` has **141** direct subclasses.

---

## 1. The verified chain

```
IEntity
  └─ GenericEntity            (141 direct subclasses — the broad base for ALL entities)
        └─ BaseGameEntity
             └─ GameEntity     (the simulated "actor" branch — only 3 leaves)
                  ├─ BaseVehicle ─ Vehicle
                  ├─ ChimeraCharacter
                  └─ Turret
```

- **`GenericEntity`** is the base for *everything placeable*: not just actors but also managers,
  cameras, decals, triggers, waypoints, terrain, particle effects, generators, game modes, weather —
  e.g. `AIWorld`, `DestructionManager`, `GenericTerrainEntity`, `ParticleEffectEntity`, `BaseGameMode`,
  `CameraBase`, `DecalEntity`, `CrossroadEntity`, `AIWaypoint`, `CommentEntity`.
- **`GameEntity`** is the narrow branch of **physically simulated actors**: **Vehicle** (via
  `BaseVehicle`), **Character** (`ChimeraCharacter`), **Turret**. These are the things with rich
  compartment/damage/simulation stacks.
- Each entity is a **two-class pair** (`GenericEntity` + `GenericEntityClass`), like components.

## 2. Entity vs component vs system (the three nouns)

- **Entity** = a thing in the world (an instance placed in a `.ent`, from a `.et` prefab).
- **Component** = a capability attached to an entity (weapon, storage, damage, sound…). See
  [Components](../05_Components/README.md).
- **System** (`GameSystem`/`WorldSystem`) = world-wide logic that operates over entities each tick. See
  [Scripting §4](../06_Scripts/ScriptingSystem.md).

## 3. Slots — how children attach

Child entities/items attach at **slots**, which are points on the parent:
- **`EntitySlotInfo <- PointInfo`** — a slot is a named point (a `PivotID`/memory point) where a child
  attaches with an offset/rotation.
- Specializations: **`InventoryStorageSlot`** (items in storages), **`BaseCompartmentSlot`** (crew
  seats), and weapon/wheel/turret slots. Managed by **`SlotManagerComponent`** / `BaseSlotComponent`.
- This is the unifying mechanism behind everything already documented: a weapon in `v_gun_01`
  (turret), a wheel at `v_wheel_L01` (vehicle), a magazine in a weapon storage, a soldier in a
  compartment, a scope on a rail — **all are children slotted onto memory points**.

## 4. Lifecycle

Entities/components run through lifecycle events (`OnPostInit`, `EOnInit`, `EOnFrame`, `EOnActivate`,
`OnDelete`, …), each enabled via **`SetEventMask`** (opt-in), plus editor hooks (`_WB_*`). Gotcha: don't
reference the parent entity in a component's destructor. (BIKI *Entity Lifecycle*.)

## 5. Prefabs realise entities

An entity type is authored as a **prefab** (`.et`) that inherits a base and overrides values, then
placed as an **instance** in a world (`.ent`). The prefab's root line names the entity class
(`Vehicle : "{GUID}…/Vehicle_Base.et" { … }`). See [Prefabs](../03_Prefabs/README.md).

## 6. Real examples

| Entity | Class chain | Notes |
|---|---|---|
| A car | `Vehicle <- BaseVehicle <- GameEntity` | compartments, wheeled simulation, damage |
| A soldier | `ChimeraCharacter <- GameEntity` | 60 components (controller, inventory, damage, AI) |
| A turret | `Turret <- GameEntity` | aiming, weapon slot `v_gun_01`, gunner seat |
| Muzzle flash | `ParticleEffectEntity <- GenericEntity` | not an actor — a generic entity |
| Terrain | `GenericTerrainEntity <- GenericEntity` | the ground |

## 7. Relationships & sources

- **Cross-refs:** [04_Entities](README.md), [05_Components](../05_Components/README.md),
  [03_Prefabs](../03_Prefabs/README.md), [06_Scripts](../06_Scripts/ScriptingSystem.md),
  [ARCHITECTURE_OVERVIEW](../ARCHITECTURE_OVERVIEW.md), and every system deep-dive (each documents a
  concrete entity/component stack). [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
- **Sources:** `catalog.db` `classes` (verified hierarchy); public Script API `GenericEntity`/`GameEntity`;
  BIKI *Entity Lifecycle*, *Prefabs Basics*.
