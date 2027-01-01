# 03 — Prefabs (Entity Templates)

> The primary authoring unit of Arma Reforger: a `.et` file that serialises an **entity plus
> its component tree**, with a powerful inheritance model. Almost everything you place, spawn
> or mod is a prefab.

> **Deep-dive subpage:** [Prefab System](PrefabSystem.md) ✅ — **166 entity classes → 19,573 prefabs**
> (composition over subclassing; **96.2% inherit**, 743 roots); `.et` vs `.ct`; inheritance/override +
> final-instance override; nested prefabs; GUID refs (no `.meta`); prefab data; bulk = props/buildings/
> destructibles.

**Importance:** Critical · **Modding complexity:** Beginner→Advanced · **Learning difficulty:** Medium
**Performance impact:** indirect (via components) · **Depends on:** [02 Resource System](../02_ResourceSystem/),
[04 Entities](../04_Entities/), [05 Components](../05_Components/) · **Vanilla count:** 19,573 (1.9.0.42).

---

## What it is
A **prefab** (`.et`, "Entity Template") is a saved entity: a root **entity class** carrying a
tree of **components** (and their nested components/config objects), with all properties filled
in. Instantiating a prefab creates that entity in the world. Prefabs are the unit of reuse,
inheritance and placement.

## Why it exists
- **Author once, place/spawn many.** A weapon, vehicle, building, character or system is
  defined once as a prefab and reused everywhere.
- **Inheritance.** A prefab can inherit another and override only what differs — the backbone
  of Reforger content (a rifle family shares one base; 565 destructible props share one base).
- **Separation of data and code.** Behaviour lives in components/scripts; a prefab is the
  *configured data* that wires them together — editable in Workbench without touching code.

## How it works

### Grammar
```
EntityClass : "{parentGUID}Prefabs/…/Parent.et" {   // inherits a parent prefab
 ID "…"                                              // entity id (kept from parent on inherit)
 components {
  ComponentClass "{GUID}" { <properties>             // a component + its configured values
   components { <nested components> }                //   components can nest components
  }
  OtherComponent "{GUID}" : "{tGUID}…Base.ct" { }    //   component inheriting a .ct template
 }
 <entity-level properties>
}
```
A **root/base** prefab has no parent: `EntityClass { … }`. Vanilla has **743 root prefabs**;
the other 18,830 inherit.

### Entity classes (the root type)
The first token is the runtime entity class. Top vanilla classes:
`GenericEntity` (11,121), `StaticModelEntity` (1,739), `SCR_DestructibleBuildingEntity` (1,300),
`SCR_DestructibleEntity` (1,155), `GameEntity`, `Building`, `Tree`, `SCR_ChimeraCharacter` (375).
See [04 Entities](../04_Entities/) for what each class provides.

### Inheritance model (crucial)
A child prefab is **parent + overrides**. Components are matched by **GUID**: the child re-lists
a component's GUID and overrides only the properties it changes, or adds new components. The
child **keeps the parent's entity `ID`**. Example — `Weapon_Base.et` (root) defines Persistence,
signals, sound, mesh slot and the attachments-storage with aiming/sway/recoil attributes;
`Rifle_Base.et` inherits it and **adds** the M16A2 mesh, `SightsComponent`, `MuzzleComponent`
(with casing + muzzle-flash effects and a `FireMode_Single.conf`), `WeaponAnimationComponent`,
`ActionsManagerComponent` and gamepad trigger effects. Its children specialise further:
`LongRangeRifle_Base`, `Rifle_AK74_base`, `Rifle_M16A2_base`, `Rifle_VZ58_base`.

### Component tree & references
Inside `components{}` each entry is `ComponentClass "{GUID}" { … }`. Components **nest**
(a `WeaponComponent` contains `SightsComponent`, `MuzzleComponent`, `WeaponAnimationComponent`),
and reference external resources by `{GUID}path` — models (`.xob`), particles (`.ptc`), configs
(`.conf`), animation instances (`.asi`), component templates (`.ct`). `PivotID`s (e.g. `"eye"`,
`"w_bolt"`, `"barrel_chamber"`, `"slot_barrel_muzzle"`) bind component points to the model's
memory points ([12 Models](../12_Models/)).

## Prefab families in the tree
`Prefabs/` is organised by domain: `Structures` (7,162), `Props` (2,591), `Vehicles` (1,487),
`Compositions` (826 — multi-entity groups), `Characters` (725), `Weapons` (717), `Vegetation`
(626), `World`, `WEGenerators`, `Items`, `MP`, `Systems`. Most-inherited bases:
`DestructibleMultiPhase_Props_Base` (565 children), `Building_Base` (286), `DestructibleGlass_Base` (253),
`Door_Base` (249).

### PrefabsEditable & PrefabLibrary
- `PrefabsEditable/` — editor-facing editable variants used when placing/editing in the World/
  Game editors.
- `PrefabLibrary/` — the Workbench palette/catalogue that groups prefabs for browsing.
Both are covered in [08 World Editor](../08_WorldEditor/).

## Typical modding workflow
1. Find the closest vanilla base (search this DB / app).
2. **Inherit** it into your addon (Workbench → new GUID) — do not copy `.et` text by hand.
3. Override only what differs (mesh, configs, component values), add components as needed.
4. Place in a world or spawn at runtime; the entity is built from the resolved component tree.

## Engine limitations / notes
- **Override, don't fork.** Inheriting keeps you in sync with base fixes; deep-copying loses that.
- Component identity is by **GUID** — hand-editing GUIDs breaks override matching.
- Very deep chains (base → family → variant → instance) are normal; use the app's inheritance
  view to trace them.
- Removing/renaming a base prefab breaks all inheritors (dangling parent GUID).

## Can it be safely modified? / Inheritance preferred?
Vanilla prefabs: read-only — **inherit**. Inheritance is the intended, strongly-preferred path;
duplication is a last resort.

## Real vanilla example
`Prefabs/Weapons/Core/Rifle_Base.et` (importance *Frequently Used*, complexity *Advanced*):
inherits `Weapon_Base`, adds 9 components, references a model/particles/fire-mode config, and is
itself the base for 4 rifle families — open it in the app to walk the tree and its children.

---
_Sources: extracted `Rifle_Base.et`, `Weapon_Base.et`; `02_INDEX\catalog.db` (prefabs, components, refs)._
