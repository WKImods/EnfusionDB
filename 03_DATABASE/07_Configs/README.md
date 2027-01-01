# 07 — Configs

> Standalone, typed data resources (`.conf`). A config is a serialised **BaseContainer** — an
> instance of a script config class — used to parameterise gameplay without touching prefabs or
> code. Vanilla 1.9.0.42 ships **2,654** of them.

> **Deep-dive subpage:** [Config System](ConfigSystem.md) ✅ — `.conf` = serialised `BaseContainer` of a
> `[BaseContainerProps]` config-root class (297 classes); config composition (reusable data shared by many
> prefabs); inheritance/override; where used (vehicle sim/weapons/items/persistence/factions).

**Importance:** Very Important · **Modding complexity:** Beginner→Intermediate · **Learning difficulty:** Low-Medium
**Performance impact:** none (data) · **Depends on:** [02 Resource System](../02_ResourceSystem/),
[06 Scripts](../06_Scripts/) · **Consumed by:** [03 Prefabs](../03_Prefabs/), [05 Components](../05_Components/).

---

## What it is
A **config** (`.conf`) is a reusable, named bundle of typed data — a fire mode, a ballistic
table, a loadout, a UI-info block, a magazine indicator, a trigger effect. It is an instance of
a **config class** (a script class marked `[BaseContainerProps()]`), saved as a resource and
referenced by GUID.

## Why it exists
- **Share tuned data** across many prefabs/components (one `FireMode_Single.conf` used by many weapons).
- **Separate balance/data from structure** — designers edit `.conf` values without opening prefabs
  or writing code.
- **Register engine data** — resource-type registrations, destruction settings, clutter, actions
  all live as configs under `Configs/`.

## How it works

### Grammar (identical BaseContainer syntax to prefab data)
```
RootConfigClass {                    // = a [BaseContainerProps] script class
 UIName "Single"
 SomeArray {
  MemberClass "{GUID}" { <props>     // nested inline objects carry their own GUID
   NestedArray { 0 0 0 0 }           // arrays are brace lists
  }
 }
}
```
A config may **inherit**: `RootConfigClass : "{parentGUID}…/Parent.conf" { overrides }` — same
override model as prefabs. Minimal real example — `FireMode_Single.conf`:
```
BaseFireMode { UIName "Single" }
```
Richer real example — `Configs/Weapons/AIBallisticTables/AIBT_Rocket_Base.conf`: a
`BallisticTableArray` holding many `BallisticTable "{GUID}"` entries with coefficients and data arrays.

### Config classes (where the schema comes from)
The root token names a script class declared with `[BaseContainerProps()]` in `.c`
([06 Scripts](../06_Scripts/)). That class's fields (with `[Attribute]`) define what the `.conf`
can contain and how Workbench edits it. So **every config type is backed by a script class**.

### How configs are used
Prefabs/components reference a config by `{GUID}path`:
- `… FireModes { BaseFireMode … : "{…}FireMode_Single.conf" {} }` (weapon fire mode)
- `m_MagIndicator … : "{…}Configs/WeaponInfo/MagazineIndicators/ak74_30.conf"`
- `GamepadTriggerEffect … : "{…}Configs/…/TriggerEffect_FireMedium.conf"`
At load the config is resolved and its data applied to the component.

## Config families (`Configs/` tree)
`System` (217), `Clutter` (193), `ResourceTypes` (150 — registers resource/asset types),
`Weapons` (115 — ballistics, fire behaviour), `Editor` (104), `Systems` (98), `Loadouts` (79 —
faction/role gear), `Destruction` (62), `Resources` (59), `WLib` (53), `Workbench` (53),
`Actions` (49). Weapon-specific configs also live under `Prefabs/Weapons/Core/Configs/`
(FireModes, TriggerEffects) alongside the prefabs that use them.

## Typical modding workflow
1. Reuse a vanilla config by referencing its GUID, or **inherit** it (`: "{GUID}vanilla.conf"`)
   and override a few values.
2. New config *type*: write a `[BaseContainerProps()]` class in script, then create `.conf`
   instances of it in Workbench.
3. Point your prefab/component at the config by GUID.

## Engine limitations / notes
- A `.conf` is only as flexible as its backing config class — you can't add fields the class
  doesn't declare; extend the script class first.
- Inherit rather than duplicate so balance updates in the base propagate.
- Configs are pure data: no lifecycle, no per-frame cost.

## Can it be safely modified? / Inheritance preferred?
Vanilla `.conf`: read-only — **inherit** and override. New config classes go in your own scripts.

## Real vanilla example
`FireMode_Single.conf` (`BaseFireMode`, one line) vs `AIBT_Rocket_Base.conf`
(`BallisticTableArray`, dozens of nested tables) — the same grammar scaling from trivial to
data-heavy. `Rifle_Base.et` consumes the former as its fire mode.

---
_Sources: extracted `FireMode_Single.conf`, `AIBT_Rocket_Base.conf`; `Rifle_Base.et` references;
`02_INDEX\catalog.db`._
