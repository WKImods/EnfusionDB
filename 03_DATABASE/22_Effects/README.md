# 22 — Effects (Particles & VFX)

> Visual effects: **particle effects** (`.ptc`) played by **effect components** at model memory points
> — muzzle flashes, casings, impacts, smoke, flares. Vanilla 1.9.0.42 ships 440 particle effects.

> **Deep-dive subpage:** [Effects & Particles](EffectsParticles.md) ✅ — `.ptc`→`ParticleEffectEntity`→
> systems; effect components (muzzle/case/exhaust/impact/dust/rocket-trace); destruction debris/particle
> spawnables (5,771×/5,769×, tied to multiphase destruction); decals & ambient; **gamepad haptic** effects.

**Importance:** Useful · **Modding complexity:** Intermediate · **Learning difficulty:** Medium
**Performance impact:** medium-high (overdraw, spawn rate) · **Depends on:** [11 Textures](../11_Textures/),
[12 Models](../12_Models/) (pivots) · **Triggered by:** [15 Weapons](../15_Weapons/), damage, gameplay.

---

## What it is
Effects are **particle systems** (`.ptc`) — emitters spawning textured, animated particles (flash,
smoke, sparks, casings, dust) — instantiated by **effect components** at the right place/time.

## Why it exists
- Sell gameplay feedback (a shot, a hit, an explosion) visually, decoupled from the logic that triggers it.
- Reuse tuned effects across weapons/vehicles/world via references.

## How it works

### Particle effects (`.ptc`)
Authored in the Workbench **Particle editor**: emitters with lifetime, velocity, colour/size curves,
textures ([11 Textures](../11_Textures/)) and blend modes. Referenced by GUID from components
(e.g. `Particles/Weapon/Casing_762x54.ptc`, `Muzzle_SVD.ptc`).

### Effect components (this DB, by usage)
Number: prefabs that name the component themselves.
- **`SCR_MuzzleEffectComponent`** (41) — muzzle flash (overridable by attachment, e.g. suppressor).
- **`CaseEjectingEffectComponent`** (27) — spent casing at the `w_bolt` pivot.
- **`HitEffectComponent`** (48) — impact effects (by surface/material).
- **`SCR_EffectsModuleComponent`** / **`…AreaMeshComponent`** (33/13) — placed/area effects (editor).
- **`SCR_FlareEffectComponent`** (13) — flares/illumination.

### Placement & timing
Effects spawn at **model memory points** ([12 Models](../12_Models/)) — muzzle at `barrel_muzzle`,
casing at `w_bolt` with an offset/angle (as seen in `Rifle_Base.et`). Timing is driven by the
triggering system (firing, a hit event, a signal).

### Surfaces
Impact effects vary by the hit **`.gamemat`** surface ([10 Materials](../10_Materials/)) — dirt vs
metal vs wood puffs — same surface data that drives audio.

## Typical modding workflow
1. Author a **`.ptc`** in the Particle editor (emitters, curves, textures, blend).
2. Add the matching **effect component** to your prefab and point it at the `.ptc`.
3. Bind it to a **memory point** (muzzle/bolt/hit) with position/angle offsets.
4. Hook surface-based impact effects to `.gamemat`s; test spawn rates for performance.

## Engine limitations / notes
- Effects are **triggered** — a `.ptc` alone does nothing without a component + trigger.
- Wrong/missing **memory point** places the effect incorrectly (flash at the wrong spot).
- Overdraw and spawn rate are the perf cost — keep particle counts/lifetimes sane, especially for
  effects that can stack (many shooters).
- Impact variety needs correct `.gamemat` surfaces.

## Can it be safely modified? / Inheritance preferred?
Ship your **own** `.ptc` and reference it; reuse vanilla effects by GUID where they fit. Effects are
assets + components — compose, don't fork.

## Real vanilla example
`Rifle_Base.et`'s `MuzzleComponent` nests a `CaseEjectingEffectComponent` (`Casing_Rifle.ptc` at
`w_bolt`, angled) + `SCR_MuzzleEffectComponent` (`Muzzle_Base_Medium_01.ptc`, override-by-attachment) —
casing + flash wired to memory points, the canonical weapon VFX.

---
_Sources: `Rifle_Base.et` particle references; `02_INDEX\catalog.db` (effect components); `Particles/` tree._
