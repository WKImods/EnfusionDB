# 04 — Entities

> The runtime objects that populate the world. An entity is the **root** of every prefab; its
> class provides transform, hierarchy and the container that holds [components](../05_Components/).

> **Deep-dive subpage:** [Entity Hierarchy](EntityHierarchy.md) ✅ — verified chain `IEntity → GenericEntity
> (141 children) → BaseGameEntity → GameEntity → {Vehicle, ChimeraCharacter, Turret}`; entity vs component
> vs system; **slots** (`EntitySlotInfo <- PointInfo`, `InventoryStorageSlot`/`CompartmentSlot`, `SlotManagerComponent`)
> as the unifying attach mechanism at memory points; lifecycle.

**Importance:** Critical · **Modding complexity:** Intermediate→Expert · **Learning difficulty:** Medium
**Performance impact:** medium (entity count, event masks) · **Depends on:** [05 Components](../05_Components/),
[06 Scripts](../06_Scripts/) · **Consumed by:** [03 Prefabs](../03_Prefabs/), [08 World Editor](../08_WorldEditor/).

---

## What it is
An **entity** is a thing that exists in the world — a rifle, a soldier, a building, a game-mode
manager. It has a transform, a place in the entity hierarchy (parent/children), and a set of
**components** that give it behaviour and data. A [prefab](../03_Prefabs/) is the saved template;
the **entity is the live instance** created from it. The entity *class* (first token of a prefab)
is code; the prefab is the configured data.

## Why it exists
- Provides the minimal shared contract every world object needs (transform, hierarchy,
  component container, world registration, events).
- Lets behaviour be **composed from components** rather than baked into deep class trees — most
  content uses a generic entity class + components, not a bespoke entity subclass.

## How it works

### The entity class hierarchy (from vanilla scripts)
```
IEntity                         abstract root — identity, transform, hierarchy, components
└─ GenericEntity                the workhorse base (141 direct subclasses)
   ├─ BaseGameEntity
   │  └─ GameEntity
   │     ├─ BaseVehicle         vehicles  → see [14 Vehicles](../14_Vehicles/)
   │     ├─ ChimeraCharacter    characters→ see [16 Characters](../16_Characters/)
   │     └─ Turret
   ├─ StaticModelEntity         a static mesh (1,739 prefabs use it)
   ├─ AIWaypoint, AIWorld …     AI scaffolding → [17 AI](../17_AI/)
   └─ (many specialised entities)
```
Script-side gameplay entities extend these, e.g. `SCR_DestructibleBuildingEntity` (1,300 prefabs),
`SCR_DestructibleEntity` (1,155). The **entity class is chosen per prefab root** and rarely
changed — behaviour is added by components instead.

### Entity vs component
- **Entity** = the object + transform + hierarchy + event pump.
- **Component** = a modular capability attached to it (mesh, weapon, damage, replication…).
An entity with no components is an empty transform; almost all capability comes from components.

### Lifecycle & events
Entities receive engine events (frame, init, contact, physics…) that are opted into via an
**event mask** (see [05 Components](../05_Components/) for `SetEventMask`/`EOnFrame`), keeping
per-frame work limited to entities that need it — the main performance lever.

### Top entity classes in vanilla (by prefab count)
`GenericEntity` 11,121 · `StaticModelEntity` 1,739 · `SCR_DestructibleBuildingEntity` 1,300 ·
`SCR_DestructibleEntity` 1,155 · `GameEntity` 624 · `Building` 528 · `Tree` 440 ·
`SCR_ChimeraCharacter` 375 (game version 1.9.0.42).

## Relationships & dependencies
- Realised through [03 Prefabs](../03_Prefabs/) (a prefab *is* an entity + components).
- Behaviour supplied by [05 Components](../05_Components/); classes defined in [06 Scripts](../06_Scripts/).
- Placed/spawned by [08 World Editor](../08_WorldEditor/) and gameplay code ([23](../23_GameplayFramework/)).

## Typical modding workflow
1. **Prefer composition:** use `GenericEntity` (or the nearest existing entity class) and add
   components; you rarely write a new entity class.
2. Write a custom entity class only for engine-level needs (a novel physics/hierarchy object).
   That's Advanced→Expert and done in [06 Scripts](../06_Scripts/) (`class My : GenericEntity`).
3. Spawn at runtime via the entity/prefab API, or place in a world.

## Engine limitations / notes
- The **root entity class is fixed by the prefab**; switching it is a structural change, not an override.
- Server-authoritative: gameplay entities are created on the server and replicated (see
  [20 Networking](../20_Networking/) / `RplComponent`).
- Over-using per-frame events across many entities is the classic performance pitfall — gate with
  event masks.

## Can it be safely modified? / Inheritance preferred?
You extend entity classes by **inheritance** in script, but for content you compose with
components rather than subclassing. Vanilla entity classes are engine/BI code — extend, don't fork.

## Real vanilla example
`Rifle_Base.et`'s root class is `GenericEntity` — all its rifle behaviour comes from components
(`WeaponComponent`, `MuzzleComponent`, …), illustrating the compose-over-subclass principle.
`BaseVehicle`/`ChimeraCharacter` show the specialised branch for vehicles and characters.

---
_Sources: `02_INDEX\catalog.db` (classes hierarchy, prefab entity-class counts); extracted vanilla scripts._
