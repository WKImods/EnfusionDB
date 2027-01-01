# 06 — Scripts (EnforceScript)

> The gameplay programming layer. Vanilla 1.9.0.42 ships **6,674 `.c` files** with **9,247 class declarations** —
> entity classes, components, managers, configs and UI logic — in Bohemia's **EnforceScript**
> language, documented by the official ScriptAPI.

> **Deep-dive subpage:** [Scripting System](ScriptingSystem.md) ✅ — EnforceScript (C#-like); most-
> subclassed roots (`ScriptComponent` 175, `GenericEntity` 141, `GameSystem` 106, `ScriptAndConfig` 160);
> two-class component pattern; config-backed classes; attributes (`[Attribute]`/`[BaseContainerProps]`);
> `modded` override (only 6× in vanilla = mod mechanism); modules/`.gproj`; systems.

> **Practice page:** [Testing without Manual Work](AutomatedTesting.md): compile without a window, a test
> addon that plays the game, a second player on one PC.

**Importance:** Critical · **Modding complexity:** Intermediate→Expert · **Learning difficulty:** High
**Performance impact:** high (your code runs in the sim) · **Defines:** [04 Entities](../04_Entities/),
[05 Components](../05_Components/), [07 Configs](../07_Configs/) · **Reference:** the official Script API (below).

---

## What it is
**EnforceScript** (`.c`) is Enfusion's statically-typed, class-based scripting language (C-like
syntax, managed memory). It defines the classes that back entities, components, game systems,
configs and UI. Engine (C++) types are exposed to script as classes too, so the `scripts/` tree
contains both **engine bindings** and **gameplay code**.

## Why it exists
- Gameplay is authored in script (fast iteration, hot-reload in Workbench) while the engine core
  stays in C++.
- A single language ties together entities, components, configs and UI — and gives mods a
  first-class way to extend or **override** vanilla behaviour.

## How it works

### Source tree (`scripts/`)
| Module | Files | Role |
|---|---:|---|
| `Game` | 5,646 | gameplay: components, entities, game modes, UI, managers (`SCR_*`) |
| `GameLib` | 512 | shared gameplay library types |
| `Core` | 243 | engine base bindings (IEntity, GenericComponent, math, containers…) |
| `WorkbenchGame` | 129 | in-editor tools / plugins |
| `GameCode`, `WorkbenchGameCommon`, `WorkbenchCommon`, `Autotest`, `Workbench` | 146 | build/editor/test glue |

### Language essentials
- **Classes & single inheritance:** `class SCR_Foo : Bar { … }`. No multiple inheritance.
- **Modifiers:** `sealed` (no subclassing), `private/protected`, `static`, `const`.
- **`modded` — the mod override mechanism:** `modded class SCR_Foo { override void Bar(){…} }`
  overlays a vanilla class without editing it. This is *the* primary way mods change vanilla
  behaviour (paired with prefab inheritance).
- **Memory:** managed references; `ref` for owning members, `Class.Cast(x)` for safe downcasts.
- **Attributes:** `[Attribute(...)]` (expose to editor), `[RplProp]`/`[RplRpc]` (replication),
  `[BaseContainerProps()]` (make a class configurable as a `.conf`).
- **Docs:** `/*! \addtogroup … */` Doxygen comments generate the official ScriptAPI.

### Class categories (what the classes are)
- **Entity classes** → [04 Entities](../04_Entities/) (e.g. `SCR_DestructibleBuildingEntity`).
- **Components** → [05 Components](../05_Components/) (two-class pattern; 175 direct `ScriptComponent` subclasses).
- **Managers / systems** — game-mode, faction, inventory, AI managers.
- **Config classes** (`[BaseContainerProps]`) → serialised as [07 Configs](../07_Configs/) `.conf`.
- **UI logic** — `ScriptedWidgetComponent` subclasses ([19 UI](../19_UI/)).
- **Enums & data structs.**

### Naming convention
`SCR_` prefixes **Bohemia gameplay** classes (the `Game` module). Engine-bound classes have no
prefix (`GenericEntity`, `RplComponent`). Mods use their own prefix to avoid collisions.

### The official ScriptAPI
The full class reference (Doxygen) comes with the Arma Reforger Tools, folder
`Workbench\docs\ArmaReforgerScriptAPIPublic`, and is also online (see
[OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md)) — every engine and
script class, its members and inheritance. This DB's class catalog (`02_INDEX\catalog.db.classes`,
searchable in the app with hierarchy view) is the queryable index over the vanilla scripts.

## Typical modding workflow
1. Add `.c` files under your addon `scripts/` (mirrors vanilla layout).
2. **New behaviour:** define a `ScriptComponent` (two-class) or a config class.
3. **Change vanilla behaviour:** `modded class SCR_X { override … }` — minimal, update-safe.
4. Compile/hot-reload in Workbench; use the Script Editor + logs to debug.

## Engine limitations / notes
- Single inheritance only; compose via components instead of deep trees.
- `modded` overlays are powerful but load-order sensitive — keep overrides small and targeted.
- Server-authoritative model: guard networked writes with replication; check `Replication`/owner
  before mutating shared state ([20 Networking](../20_Networking/)).
- Hot-reload covers most script changes; some (new components/attributes) need a prefab/editor refresh.

## Can it be safely modified? / Inheritance preferred?
Never edit vanilla `.c`. Extend by **new classes** or **`modded` overrides** — both strongly
preferred and update-safe.

## Real vanilla example
`scripts/Game/Weapon/Melee/SCR_BayonetComponent.c` (see [05 Components](../05_Components/)) — a
compact `ScriptComponent` with the two-class pattern, an `[RplRpc]` broadcast, and a sibling-
component lookup: the idiomatic shape of nearly all gameplay scripts.

---
_Sources: extracted `scripts/` tree + `SCR_BayonetComponent.c`; `02_INDEX\catalog.db` (table `classes`);
official ScriptAPI._
