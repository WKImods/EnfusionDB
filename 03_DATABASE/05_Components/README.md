# 05 — Components

> Modular units of behaviour and data attached to [entities](../04_Entities/). Enfusion is a
> composition engine: capability comes from components, not deep entity subclassing. This is
> the single most important system to master for modding.

> **Deep-dive subpage:** [Component System](ComponentSystem.md) ✅ — base hierarchy `GenericComponent →
> GameComponent (59) / ScriptComponent (175) → ScriptGameComponent` (1,193 component classes); two-class
> pattern; **slot components vs behavior components** (attach children at memory points); creation rules
> `DependsOn`/`Requires`/`CannotCombine`; attach/nesting in prefab `components{}`.

**Importance:** Critical · **Modding complexity:** Intermediate→Advanced · **Learning difficulty:** Medium-High
**Performance impact:** high (lifecycle & per-frame) · **Depends on:** [04 Entities](../04_Entities/),
[06 Scripts](../06_Scripts/) · **Used throughout** [03 Prefabs](../03_Prefabs/). 596 distinct components are used in vanilla 1.9.0.42.

---

## What it is
A **component** is a self-contained capability plugged into an entity: a mesh, a weapon, damage
handling, replication, an inventory, a camera. An entity's behaviour is the sum of its
components. In a prefab they appear in the `components { … }` tree ([03 Prefabs](../03_Prefabs/)).

## Why it exists
- **Composition over inheritance** — mix capabilities freely instead of exploding class trees.
- **Reuse** — the same `RplComponent` (part of 12,800 prefabs) or `SCR_EditableEntityComponent`
  (1,930) is shared across wildly different entities.
- **Editor-friendly** — components expose `[Attribute]` properties that authors tune per prefab
  in Workbench without code.

## How it works

### Class roots
```
GenericComponent          engine components (29 script subclasses)
ScriptComponent           script-authored gameplay components (175 direct subclasses)
ScriptedWidgetComponent   UI components (161) → see [19 UI](../19_UI/)
GameComponent / SCR_Base…Component   further engine/framework roots
```
Most vanilla gameplay components derive from **`ScriptComponent`**; UI ones from
`ScriptedWidgetComponent`.

### The two-class pattern (defining a script component)
Every scripted component is **two classes**:
```c
class SCR_BayonetComponentClass : ScriptComponentClass {}   // companion "Class" — shared/meta
class SCR_BayonetComponent      : ScriptComponent           // the instance + logic
{
    protected float m_fBloodStainLevel = 0;
    [RplRpc(RplChannel.Reliable, RplRcver.Broadcast)]
    protected void Rpc_AddBloodToBayonet() { … GetOwner().FindComponent(…) … }
}
```
- **`…ComponentClass : ScriptComponentClass`** holds per-*prefab* shared metadata/settings (often
  empty). One instance exists per component *type*.
- **`…Component : ScriptComponent`** is the per-*entity* instance carrying state and methods.
This mirror is Enfusion's class/object split; the engine pairs them by name.

### Lifecycle & events
Key overrides: `OnPostInit(IEntity owner)` (setup after the entity exists), `OnDelete`,
and per-frame `EOnFrame` — the latter only fires if you opt in with `SetEventMask(owner,
EntityEvent.FRAME)`. **Gating events is the main performance discipline.**

### Accessing other components
```c
auto mat = ParametricMaterialInstanceComponent.Cast(
              GetOwner().FindComponent(ParametricMaterialInstanceComponent));
```
`GetOwner()` → the entity; `FindComponent(Type)` → sibling component; `.Cast()` → safe downcast.

### Editor attributes & replication
- `[Attribute("default", UIWidgets.…, "label")]` exposes a field in Workbench.
- `[RplProp()]` replicates a field; `[RplRpc(...)]` + `Rpc(func)` calls across the network
  (see [20 Networking](../20_Networking/)). Replicated entities carry an `RplComponent`.

### Component templates (`.ct`)
A `.ct` is a **pre-configured component saved as a resource**, inheritable from a prefab:
`MuzzleComponent "{…}" : "{…}MuzzleComponent_Base.ct"`. Lets many prefabs share a tuned
component setup (see [02 Resource System](../02_ResourceSystem/)).

## Most-used vanilla components (importance = usage)
`MeshObject` 16,144 (9,691) · `RigidBody` 15,305 (4,171) · `RplComponent` 12,800 (1,837, replication) ·
`Hierarchy` 8,662 (869) · `SCR_DestructionMultiPhaseComponent` 6,791 (2,387) · `Persistence` 5,373 (51) ·
`ActionsManagerComponent` 4,205 (936, interactions) · `SCR_PreviewEntityComponent` 2,275 (1,831) ·
`SCR_EditableEntityComponent` 1,930 (1,913, editor) · `SlotManagerComponent` 549 (296) · `DoorComponent` 443 (301).
First number: prefabs that have it, inherited included. In brackets: prefabs that name it themselves.
Browse all in the app (Component browser → who uses it).

## Typical modding workflow
1. Create `MyComponent.c` in your addon `scripts/` with the **two-class pattern**.
2. Add `[Attribute]` fields for author-tunable values; add `[RplProp]`/`[RplRpc]` if networked.
3. Implement `OnPostInit`/`EOnFrame` (gate with `SetEventMask`).
4. Add the component to a prefab in Workbench (or a `.ct` template) and configure it.

## Engine limitations / notes
- **Always provide the companion `…Class`** — a `ScriptComponent` without its `…ComponentClass`
  won't register.
- Don't do per-frame work without an event mask; prefer events (contact, damage) over polling.
- Component-to-component lookups by type are fine but cache them in `OnPostInit` rather than each frame.
- Networked state must go through `[RplProp]`/RPCs — direct writes on clients won't replicate.

## Can it be safely modified? / Inheritance preferred?
Write **new** components; to change a vanilla one's behaviour use a `modded` class override
([06 Scripts](../06_Scripts/)) rather than editing BI code. Inheritance/`modded` strongly preferred.

## Real vanilla example
`scripts/Game/Weapon/Melee/SCR_BayonetComponent.c` — minimal two-class component: tracks blood
level, adds a blood texture via a broadcast RPC, finds a sibling material component through
`GetOwner().FindComponent()`. Small, complete, idiomatic.

---
_Sources: extracted `SCR_BayonetComponent.c`; `Rifle_Base.et`; `02_INDEX\catalog.db` (classes, components)._
