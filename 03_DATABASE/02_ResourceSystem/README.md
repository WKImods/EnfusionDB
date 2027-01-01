# 02 — Resource System

> How Enfusion identifies, stores, references and resolves every asset: the GUID system,
> the reference/inheritance syntax, and the resource-type taxonomy that all other systems
> build on.

> **Deep-dive subpage:** [Resource System](ResourceSystemDeep.md) ✅ — GUID+path identity, `ResourceName`
> refs (`"{16-hex}path"`), GUID map (no `.meta`; 99,901 GUIDs / 208,749 ref edges over 224,481 files),
> Resource Manager, resource-type taxonomy, the dependency graph.

**Importance:** Critical · **Modding complexity:** Intermediate · **Learning difficulty:** Medium
**Performance impact:** load-time (resolution) · **Depends on:** [01 Project Structure](../01_ProjectStructure/)
· **Depended on by:** every other system.

---

## What it is
The resource system is Enfusion's asset-management layer. A **resource** is any addressable
file in the virtual filesystem (a prefab, model, material, config, script, sound…). Each has
a **type** (by extension) and a **GUID** (globally unique 16-hex id). Everything in the engine
refers to everything else through this system.

## Why it exists
- **Stable identity under change.** A resource is referenced by GUID, so it can be moved or
  renamed without breaking references (the GUID travels with it).
- **Uniform addressing.** One mechanism resolves any asset across all mounted paks and mods,
  independent of physical storage (see [01](../01_ProjectStructure/)).
- **Composability.** Resources reference and inherit from one another, forming the dependency
  graph that the whole game is assembled from (**208,749 reference edges** across vanilla 1.9.0.42).

## How it works

### GUIDs
A GUID is a 16-hex-digit token written in braces, e.g. `{E1F14DB52DBFBC57}`. Every registered resource
has exactly one. Scripts, terrain tiles and the shader cache have none.
In **source** projects a sidecar `.meta` stores it; in the **shipped vanilla
paks there are 0 `.meta` files** — the GUIDs are *baked directly into references*. This DB
gets the GUID↔path map from the official Workbench: **99,729 registered GUIDs**, plus 172 that only
appear in references (`02_INDEX\catalog.db`, table `guids`).

### Reference syntax (as seen in every `.et`/`.conf`/`.emat`)
| Form | Meaning |
|---|---|
| `"{GUID}path/to/res.ext"` | **external reference** — GUID + human-readable path together |
| `ClassName "{GUID}" { … }` | **inline sub-object** with its own local GUID (e.g. a component) |
| `Member ClassName "{GUID}" : "{parentGUID}parent.ext" { … }` | inline object **inheriting** a template |
| `"{GUID}"` (no path) | reference to an inline object / component instance by GUID |

Both the GUID **and** the path are stored so either can resolve the target; the **GUID is
authoritative** (survives moves), the path is for humans and tools. It can be outdated: in 1.9.0.42, 67 GUIDs are
written somewhere with a path that no longer matches.

### Resolution
At load the engine mounts all paks (one VFS) and builds a GUID→resource map. Any reference is
resolved by GUID; if a mod overlays a path, its resource participates in the same map. This is
why a mod can inherit from or point at any vanilla resource by GUID.

## Resource-type taxonomy (extension → role)
| Ext | Type | Role | System |
|---|---|---|---|
| `.et` | Entity Template (Prefab) | a gameplay object = entity + component tree | [03](../03_Prefabs/) |
| `.ct` | Component Template | reusable pre-configured component (inheritable) | [05](../05_Components/) |
| `.conf` | Config | typed `BaseContainer` data (fire modes, loadouts, UI info…) | [07](../07_Configs/) |
| `.emat` | Material | surface/shader parameters | [10](../10_Materials/) |
| `.edds` | Texture | compressed image (BC1–BC7 / BGRA) | [11](../11_Textures/) |
| `.xob` | Model | compiled mesh + LODs + colliders + memory points | [12](../12_Models/) |
| `.anm / .asi / .agr` | Animation clip / instance / graph | skeletal animation | [13](../13_Animation/) |
| `.ptc` | Particle effect | VFX | [22](../22_Effects/) |
| `.layout / .imageset` | UI layout / atlas | widgets & UI art | [19](../19_UI/) |
| `.ent` | World | a scene/world of entities | [08](../08_WorldEditor/) |
| `.wav / .acp` | Sound / audio config | audio | [21](../21_Audio/) |
| `.c` | Script | EnforceScript source (defines classes/components) | [06](../06_Scripts/) |
| `.nmn / .ntile / .ttile` | Navmesh / terrain tiles | AI & terrain | [17](../17_AI/), [09](../09_Terrain/) |

In scripts, a resource reference is typed **`ResourceName`** (an engine string type holding
the `{GUID}path` form); `Resource.Load()` / `BaseContainerTools` resolve it.

## Relationships & dependencies
Every system consumes this one. A prefab ([03](../03_Prefabs/)) references models, materials,
configs and particles; a material references textures; a world references prefabs. The catalog's
`refs` table is exactly this graph — queryable in the app (References / Referenced-by).

## Common usage (real vanilla)
From `Prefabs/Weapons/Core/Rifle_Base.et`:
- inherits its parent: `GenericEntity : "{E1F14DB52DBFBC57}Prefabs/Weapons/Core/Weapon_Base.et"`
- references a model: `Object "{C88615A5…}Assets/Weapons/Rifles/M16A2/M16A2_body.xob"`
- references a config: `… : "{D5D52E84…}Prefabs/Weapons/Core/Configs/FireModes/FireMode_Single.conf"`
- references a particle: `ParticleEffect "{A33796B9…}Particles/Weapon/Casing_Rifle.ptc"`
- a component inherits a template: `MuzzleComponent "{…}" : "{4FC83D92…}…/MuzzleComponent_Base.ct"`

One object, five reference kinds, all resolved through this system.

## Typical modding workflow
1. Never edit a vanilla resource in place — overlay via your mod.
2. To reuse: **inherit** (`: "{GUID}vanilla.et"`) or duplicate; Workbench assigns a **new GUID**.
3. Reference vanilla assets by their GUID; keep your own GUIDs unique.
4. Ship your mod; its resources mount into the same VFS and resolve alongside vanilla.

## Engine limitations / notes
- **GUID uniqueness is load-critical** — duplicate GUIDs (e.g. careless copy of a `.et` in a
  text editor) break resolution. Always duplicate through Workbench, which re-assigns.
- Deleting a resource that others reference orphans those references (dangling GUID).
- A file without a GUID (a script, a terrain tile) is still searchable by path in this DB.

## Can it be safely modified? / Inheritance preferred?
The vanilla resources: **no** — treat as read-only, overlay with a mod. Inheritance is strongly
preferred over duplication (you inherit fixes/updates and keep a small diff).

## Real vanilla example
Search `Rifle_Base` in the app → its detail shows GUID `911D6C8DC7BA2D63`, addon `ArmaReforger`,
11 outgoing references and 5 incoming — the resource system made concrete.

---
_Sources: extracted `Rifle_Base.et` / `Weapon_Base.et`; `02_INDEX\catalog.db` (guids, refs)._
