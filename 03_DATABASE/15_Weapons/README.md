# 15 — Weapons

> Fireable items: a `GenericEntity` prefab built from a weapon core (`WeaponComponent` + muzzle,
> sights, fire modes, attachments, animation) on top of the item/inventory base. Vanilla 1.9.0.42 ships
> 612 prefabs under `Prefabs/Weapons`, parts and ammunition included.

> **Deep-dive subpages:** [Weapon Core](WeaponCore.md) ✅ — `WeaponComponent`→muzzle/sights/fire-modes/
> aim-modifiers/attachments/ammo, bones `eye`/`w_bolt`/`barrel_chamber`/`barrel_muzzle`, `MaxBurst`
> fire modes. · [Turrets / Mounted Weapons](Turrets.md) ✅ — turret entity, PID aiming,
> `AimTurnTurret`/`AimElevationTurret` signals, weapon mount `v_gun_01`, gunner compartment, collider
> layer presets Weapon/FireGeo. Prefabs: `WeaponComponent` 174, `MuzzleComponent` 121, `TurretComponent` 60.

**Importance:** Very Important · **Modding complexity:** Advanced · **Learning difficulty:** Medium-High
**Performance impact:** medium · **Depends on:** [03 Prefabs](../03_Prefabs/), [05 Components](../05_Components/),
[13 Animation](../13_Animation/), [18 Inventory](../18_Inventory/).

---

## What it is
A **weapon** is a prefab whose components make an item shoot: aim/sight behaviour, a muzzle with
fire modes and effects, an attachments/storage system, weapon animation, and the interactions to use
it. It inherits a weapon base which itself extends the item/inventory base.

## Why it exists
- Compose diverse guns (rifles, handguns, launchers, MGs) from shared weapon systems.
- Keep ballistics/fire behaviour in **configs** ([07 Configs](../07_Configs/)) so variants retune data, not code.

## How it works — anatomy of `Rifle_Base.et` (the canonical example)
Inherits `Weapon_Base.et` (Persistence, signals, sound, mesh, aiming/sway/recoil attributes) and adds:
- **`WeaponComponent`** — the weapon core (`WeaponType Rifle`, UI info, obstruction), containing:
  - **`SightsComponent`** — sight/ADS (`SightsPosition` PivotID `"eye"`, `ADSTime`).
  - **`MuzzleComponent`** (inherits `MuzzleComponent_Base.ct`) — barrel/fire, containing
    `CaseEjectingEffectComponent` (casing particle at `w_bolt`) + `SCR_MuzzleEffectComponent`
    (flash), a **`FireModes`** list referencing `FireMode_Single.conf`, and aim modifiers (sway/on-hit).
  - **`WeaponAnimationComponent`** — binds the weapon animation graph ([13 Animation](../13_Animation/)).
- **`SCR_WeaponAttachmentsStorageComponent`** — item display name, IK settings, attachment storage.
- **`ActionsManagerComponent`** — action contexts at PivotIDs (`barrel_chamber`, `slot_barrel_muzzle`).
- **`WeaponGamepadEffectsManagerComponent`** — trigger effects (charged/ADS/fire `.conf`).
- Rifles add **`AttachmentSlotComponent`** (optics/muzzle/underbarrel slots).

### The weapon family component signature (this DB)
All 60 prefabs in `Prefabs/Weapons/Rifles` have `WeaponComponent`, `AttachmentSlotComponent`, `MuzzleComponent`,
`SCR_WeaponAttachmentsStorageComponent`, `SightsComponent`, `WeaponAnimationComponent`, `WeaponSoundComponent`,
`SCR_MuzzleEffectComponent` and `CaseEjectingEffectComponent`, 88% also `SCR_WeaponStatsManagerComponent`.

### Fire modes, ballistics, zeroing
- **Fire modes** are configs (`FireMode_Single/Burst/Auto.conf`) listed in the muzzle.
- **Ballistics** live in ammo/magazine configs + AI ballistic tables ([07 Configs](../07_Configs/));
  caliber is set by the magazine/ammo the weapon accepts (e.g. SVD → `Magazine_762x54_…`).
- **Sights/zeroing** via `SightsComponent` + optic prefabs; the eye PivotID aligns the sight line.

### Attachments
Optics, suppressors, muzzle devices, bipods and underbarrel items are **separate prefabs** that fit
`AttachmentSlotComponent` slots (bound to model slot memory points `slot_optics`, `slot_barrel_muzzle`,
`slot_underbarrel`). Suppressors/optics modify muzzle/sight behaviour.

## Bases to inherit
`Prefabs/Weapons/Core/` (`Weapon_Base`, `Rifle_Base`, `LongRangeRifle_Base`, `RocketPod_Base`,
`Cannon_base`, `Attachment_Base`, ammo/explosive bases) and family bases under `Rifles/`, `Handguns/`,
`Launchers/`.

## Typical modding workflow
1. Prep the model with weapon memory points (`eye`, `barrel_muzzle`, `w_bolt`/`w_trigger`, slots) + `w_` bones ([12](../12_Models/)).
2. **Inherit** the closest weapon base (`Rifle_Base`, `Handgun_*_base`, `Launcher_*_base`).
3. Set the mesh, fire-mode configs, magazine/caliber, sights, attachment slots.
4. Wire the weapon animation graph/`.asi` ([13 Animation](../13_Animation/), injection name `"Weapon"`).
5. Add to arsenal/loadouts; ensure `RplComponent` for MP. (The **Prefab Builder** scaffolds all of this.)

## Engine limitations / notes
- Non-vanilla mechanics (pump-action, revolver cylinder, belt-fed, bolt cycle) aren't modelled —
  base on the nearest family and script/animate the mechanism (the Builder flags these as MANUAL).
- The animation **injection binding name must be exactly `"Weapon"`**.
- Attachment slots must match the model's slot memory points or attachments mis-place.
- Caliber/ballistics are data (configs) — set the magazine/ammo, don't hard-code.

## Can it be safely modified? / Inheritance preferred?
**Inherit** a `Weapons/Core` base; never fork vanilla weapon prefabs. Retune via configs and slots.

## Real vanilla example
`Prefabs/Weapons/Core/Rifle_Base.et` — walked through above; base for the M16A2, AK74, VZ58 and SVD
families. The Prefab Builder inherits exactly this for rifle/marksman requests.

---
_Sources: extracted `Rifle_Base.et` / `Weapon_Base.et`; `02_INDEX\catalog.db` (weapon family stats)._
