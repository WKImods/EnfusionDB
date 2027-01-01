# Component System — deep-dive

> Components are the **capabilities** you bolt onto an entity. This documents the component base
> families, the two-class pattern, the **slot-component vs behavior-component** distinction, and the
> **creation/compatibility rules** that order and constrain them.

**Importance:** Critical · **Modding complexity:** Intermediate → Advanced · **Status:** ✅ complete
**Scale in 1.9.0.42:** **1,193** classes ending in `Component`. **Verified from:** `catalog.db` `classes`.

---

## 1. Base hierarchy

```
GenericComponent                      (root component class — native)
   ├─ GameComponent      (59 direct)  — engine/native components (RigidBody, simulations, managers, slots)
   └─ ScriptComponent   (175 direct)  — scripted components (SCR_*, gameplay logic)
         └─ ScriptGameComponent (5)
Registration classes:  ScriptComponentClass <- GenericComponentClass   (the "…Class" half)
```

- **`GameComponent`** = engine-side components. Many don't end in "Component" as instances (e.g.
  `RigidBody`, `VehicleWheeledSimulation`) — the reason the old table `components` does not know them.
  `components_resolved` does (see [DB_GAP_ANALYSIS](../../00_META/DB_GAP_ANALYSIS.md)).
- **`ScriptComponent`** = the base most modded/gameplay components derive from.

## 2. The two-class pattern

Every scripted component is a pair: `Foo : ScriptComponent` (runtime logic) + `FooClass :
ScriptComponentClass` (static registration). See [Scripting §3](../06_Scripts/ScriptingSystem.md). This
is why each component appears twice in the index.

## 3. Slot components vs behavior components

Two roles wear the "component" name:

- **Behavior components** *do* something (weapon, storage, damage, sound, animation, simulation…).
- **Slot components** *define an attach point* on the entity where a **child entity/item** is placed:
  - `BaseSlotComponent <- GameComponent`, `BaseAttachmentSlotComponent <- GameComponent`.
  - `WeaponSlotComponent` (turret/character weapon), `CharacterWeaponSlotComponent` /
    `CharacterHandWeaponSlotComponent` / `CharacterGrenadeSlotComponent`, `SCR_WheelSlotComponent`,
    `DoorSlotComponent`, `AttachmentSlotComponent`, `TurretSlotComponent`.
  - Backed by an `EntitySlotInfo` (a memory-point `PivotID`) and managed by **`SlotManagerComponent`**.

So "attach a wheel/weapon/scope/grenade/crew" = a **slot component** places a child at a
[memory point](../04_Entities/EntityHierarchy.md#3-slots--how-children-attach). Behavior + slots together
compose an entity.

## 4. Creation & compatibility rules

`ScriptComponentClass` exposes hooks to order and constrain components on an entity:
- **`DependsOn(className)`** — enforce **creation order** (this component initialises after another).
- **`Requires(src)`** — require certain other component types be present.
- **`CannotCombine(src)`** — forbid concurrent use with an incompatible component.

Plus runtime opt-in to events via **`SetEventMask`** (`EntityEvent.INIT`, `FRAME`, …).

## 5. How components are attached (prefab)

In a prefab's `components { … }` block each component is written `ClassName "{instanceGUID}" { …params }`,
optionally inheriting a `.ct` component template (`: "{GUID}….ct"`). Components can **nest** (e.g.
`BaseVehicleNodeComponent` holds sub-components like `ControllersManagerComponent`,
`SCR_TrackedControllerComponent`). Inherited prefabs get the parent's components and override values.

## 6. Finding the right component (modding)

- Add **behavior** by picking the component for the capability (co-occurrence patterns help — the app's
  Component Wizard suggests siblings from real vanilla usage).
- Add **slots** to allow children (a wheel slot per road wheel, a weapon slot, attachment slots).
- Respect `Requires`/`DependsOn`/`CannotCombine`; keep the two-class pair for scripted components.

## 7. Relationships & sources

- **Cross-refs:** [05_Components](README.md), [04_Entities](../04_Entities/EntityHierarchy.md) (slots),
  [06_Scripts](../06_Scripts/ScriptingSystem.md) (two-class, attributes), [03_Prefabs](../03_Prefabs/README.md),
  [ARCHITECTURE_OVERVIEW](../ARCHITECTURE_OVERVIEW.md), and every system deep-dive.
- **Sources:** `catalog.db` `classes` (verified hierarchy); public Script API `ScriptComponent`/
  `ScriptComponentClass` (`DependsOn`/`Requires`/`CannotCombine`); BIKI *Prefabs Basics*.
