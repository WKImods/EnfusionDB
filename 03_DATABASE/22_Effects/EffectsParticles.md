# Effects & Particles — deep-dive

> Visual (and haptic) feedback: **particle effects** (`.ptc`) spawned as effect entities and attached to
> gameplay by **effect components** (muzzle flash, case ejection, exhaust, impact, dust, debris) — plus
> **decals**, **ambient** effects, and a parallel family of **gamepad haptic** effects.

**Importance:** Important · **Modding complexity:** Intermediate→Advanced · **Status:** ✅ complete
**Scale in 1.9.0.42:** `.ptc` **440** particle definitions.
**Usage in 1.9.0.42 (prefabs that have it, inherited included):** `SCR_DebrisSpawnable` **5,771**, `SCR_ParticleSpawnable` **5,769**,
`SCR_ImpactEffectComponent` **240**, `SCR_VehicleDustPerWheel` **208**, `SCR_MotorExhaustEffectGeneralComponent`
**204**, `ExplosionEffect` **154**, `SCR_MuzzleEffectComponent` **147**, `CaseEjectingEffectComponent` **121**.
**Verified from:** class hierarchy, extracted weapon/vehicle effect wiring.

---

## 1. Architecture

```
.ptc particle definition (440)  ──►  ParticleEffectEntity (<- GenericEntity)  /  ReplicatedParticleEffectEntity
                                          │ configured by ParticleEffectInfo (BaseContainer)
                                          │ ticked by ParticleEffectsSystem (WorldSystem)
                                          │ LOD'd by DistanceParticleEffectSystem (GameSystem)
Effect components (BaseEffectComponent)  ──►  spawn the right .ptc at the right memory point
```

## 2. Effect components (attach FX to gameplay)

`BaseEffectComponent <- GameComponent` → typed:

| Component | Used by | Effect |
|---|---|---|
| `SCR_MuzzleEffectComponent` / `MuzzleEffectComponent` | 147 / 24 | muzzle flash at `barrel_muzzle` (weapon) |
| `CaseEjectingEffectComponent` (`<- MuzzleEffectComponent`) | 121 | spent-case ejection |
| `MultiBarrelMuzzleEffectComponent` | 7 | multi-barrel flashes |
| `SCR_ImpactEffectComponent` | 240 | surface impact FX (bullet hits) |
| `HitEffectComponent` / `AIHitEffect` | 66 / 98 | hit reaction FX |
| `SCR_MotorExhaustEffectGeneralComponent` | 204 | engine exhaust smoke |
| `SCR_VehicleDustPerWheel` | 208 | speed-driven dust per road wheel |
| `RocketTraceEffectComponent` | 22 | rocket/tracer smoke trail |
| `ExplosionEffect` / `AIExplosionEffect` | 154 / 46 | explosions |
| `SCR_ParticleContactComponent` | 53 | particle-on-contact |

## 3. Destruction FX (the big numbers)

`SCR_DebrisSpawnable` (5,771×) and `SCR_ParticleSpawnable` (5,769×) mark entities as **debris / particle
sources spawned during destruction** — when a `SCR_DestructionMultiPhaseComponent` (6,791×) advances a
phase, it spawns these debris and particle effects. See
[Damage & Destruction](../24_Misc/DamageDestruction.md).

## 4. Decals & ambient

- **Decals:** `SpawnDecalEffect` (63×) — persistent surface marks (bullet holes, `Assets/Decals/…`,
  tyre tracks `TireTracks`). `SpawnParticleEffect` (45×) spawns a particle effect directly.
- **Ambient:** `SCR_AmbientInsectsEffect`, `SCR_AmbientSoundsEffect`, `DistanceParticleEffect`
  (distance-based ambient particles).

## 5. Gamepad / haptic effects (parallel family)

"Effects" also covers **controller feedback**: `VehicleGamepadEffectsManagerComponent` (240×),
`WeaponGamepadEffectsManagerComponent` (172×), `GadgetGamepadEffectsManagerComponent`,
`GamepadEffectContext` (158×), `GamepadTriggerEffect` (316×) — adaptive-trigger resistance and rumble
tied to firing, engine, and gadget states. Not visual, but managed as effects.

## 6. Real examples

- **Weapon:** `SCR_MuzzleEffectComponent` with `ParticleEffect "Particles/Weapon/Muzzle_Base_Medium_01.ptc"`
  at `barrel_muzzle`; `CaseEjectingEffectComponent` for the case.
- **Vehicle:** `SCR_VehicleDustPerWheel { m_fDustStartSpeed 10; m_fDustTopSpeed 80 }` in `Wheeled_Base.et`;
  `SCR_MotorExhaustEffectGeneralComponent` for exhaust.
- **Destruction:** debris + particle spawnables emitted per damage phase.

## 7. Authoring workflow

Author particle effects in the **Particle Editor** (`.ptc`), then attach them via the matching effect
component at a model memory point (muzzle, exhaust, wheel). Destruction effects are wired through the
destruction phases; decals via decal-spawn effects.

## 8. Relationships & sources

- **Cross-refs:** [22_Effects](README.md), [15_Weapons](../15_Weapons/WeaponCore.md) (muzzle/case),
  [14_Vehicles](../14_Vehicles/README.md) (dust/exhaust), [24_Misc](../24_Misc/DamageDestruction.md)
  (destruction debris/particles), [21_Audio](../21_Audio/AudioSystem.md) (hit sounds pair with hit FX),
  [11_Textures](../11_Textures/README.md) / [10_Materials](../10_Materials/README.md) (decal/particle
  materials), [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
- **Sources:** extracted weapon/vehicle effect wiring, class hierarchy (local reference); BIKI Particle
  Editor / effects pages; public Script API effect classes.
