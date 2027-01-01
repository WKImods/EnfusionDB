# Weapon Core System — deep-dive

> How a fireable weapon works in Enfusion: a `WeaponComponent` wrapping a **muzzle** (projectile spawn,
> fire modes, effects), **sights**, **aim modifiers** (sway/recoil/zeroing), an **attachments storage**,
> and a **magazine/ammo** pipeline — built on the item/inventory base.

**Importance:** Very Important · **Modding complexity:** Advanced · **Status:** ✅ complete
**Usage in 1.9.0.42 (prefabs that have it, inherited included):** `SightsComponent` **191**, `WeaponSoundComponent` **183**,
`WeaponComponent` **174**, `SCR_WeaponAttachmentsStorageComponent` **171**, `WeaponAnimationComponent`
**156**, `SCR_MagazineComponent` **88**, `MagazineComponent` **49**, `MuzzleComponent` **121**.
**Verified from:** extracted `Rifle_Base.et`, `MuzzleComponent_Base.ct`, FireMode configs; BIKI *Weapon
Creation*; public Script API.

---

## 1. Architecture

```
item/inventory base
   └─ WeaponComponent
        ├─ SightsComponent            (aim point: PivotID "eye")
        ├─ MuzzleComponent            (the firing pipeline)
        │    ├─ ProjectileSpawnPositions → PivotID "barrel_chamber"
        │    ├─ MuzzleEndPositions      → PivotID "barrel_muzzle"  (shot exit + flash + suppressor)
        │    ├─ FireModes { Safe, Single, Burst, Auto }
        │    ├─ SCR_MuzzleEffectComponent (muzzle flash .ptc) + CaseEjectingEffectComponent
        │    ├─ ChamberedAmmo 1
        │    └─ WeaponAimModifiers { Sway, Recoil, Zeroing }
        ├─ SCR_WeaponAttachmentsStorageComponent (muzzle/underbarrel/optic/… slots)
        ├─ WeaponAnimationComponent + WeaponSoundComponent
        └─ SCR_MagazineComponent ← Magazine_Base ← Ammo (projectiles)
```

Weapon-family bases (`Prefabs/Weapons/Core/`): `Rifle_Base`, `LongRangeRifle_Base`, `Handgun_Base`,
`MachineGun_Base`, `Launcher_Base`, `Melee_Base`, `Mortar_Base`, `Cannon_base`, plus attachments
(`Attachment_Base`, `Handguard_base`, `FlashHider_base`, `MuzzleDevice_base`), magazines
(`Magazine_Base`), ammo and explosives bases.

## 2. Muzzle & firing (from `MuzzleComponent_Base.ct` + `Rifle_Base.et`)

- **Projectile spawn:** `ProjectileSpawnPositions → PivotID "barrel_chamber"` — where the round starts.
- **Muzzle end:** `MuzzleEndPositions → PivotID "barrel_muzzle"` — shot exit; also the muzzle-flash and
  suppressor position.
- **Chamber:** `ChamberedAmmo 1` (one round chambered beyond the magazine).
- **Effects:** `SCR_MuzzleEffectComponent` (flash particle, e.g. `Particles/Weapon/Muzzle_Base_Medium_01.ptc`
  at `barrel_muzzle`) + `CaseEjectingEffectComponent` (spent-case ejection).

## 3. Fire modes (reusable configs)

Fire behaviour is a list of `BaseFireMode` configs under the muzzle, switchable by the player:

| Config | Key value | Behaviour |
|---|---|---|
| `FireMode_Safe.conf` | — | safety on (no fire) |
| `FireMode_Single.conf` | (default) | one shot per trigger pull |
| `FireMode_Burst.conf` | `MaxBurst 3` | fixed burst |
| `FireMode_Auto.conf` | `MaxBurst -1` | full auto (unlimited) |

`MaxBurst` controls rounds-per-pull (−1 = auto). A weapon lists only the modes it supports (a rifle base
ships Safe + Single; add Burst/Auto per weapon). Rate-of-fire/recoil timing is driven by the muzzle/ammo,
not these minimal configs.

## 4. Aim modifiers (real values)

`WeaponAimModifiers` on the muzzle shape handling: **Sway** (`SwayWeaponAimModifier`, 149× — e.g.
`Linear Damping 0.85 0.5 0.825`, `Angular Damping 0.95 0.3 0.4`, `ADS Multiplier 0.3`, `Focus Multiplier
0.2`, plus a **Stamina Magnitude Curve** so fatigue increases sway), **Recoil** (`RecoilWeaponAimModifier`,
133×), and **Zeroing** (`ZeroingWeaponAimModifier`, 118× — sight distance zeroing).

## 5. Sights & optics

`SightsComponent` (191×) with `PivotID "eye"` = the aim/ADS point. Optics/collimators attach via slots
and define a reticle projection plane (BIKI *Weapon Collimator/Optic Creation*): a grayscale reticle
texture, projection-plane edges via memory points (e.g. `collimator_BR`/`collimator_TL`), and colliders
on **Weapon** + **FireGeo** layer presets.

## 6. Bones / memory points (real, from Rifle_Base + MuzzleComponent)

| Purpose | PivotID |
|---|---|
| Aim / ADS eye point | `eye` |
| Bolt | `w_bolt` |
| Projectile spawn / chamber | `barrel_chamber` |
| Muzzle end (exit, flash, suppressor) | `barrel_muzzle` |
| Muzzle attachment slot | `slot_barrel_muzzle` |
| (attachment slots, general) | `slot_*` / snap `snap_*` |

## 7. Attachments

`SCR_WeaponAttachmentsStorageComponent` (171×) manages attachment slots: **muzzle** (suppressor/flash
hider — `AttachmentMuzzle*` typed by caliber: `556_45`, `762_39`, `762_51`, `762_54`, `545_39`, `9_19`,
`9_18`, `45`, `308`), **underbarrel** (`AttachmentUnderBarrelM203`/`GP25` grenade launchers), **optics**,
**magazines**. Attachment types inherit `BaseAttachmentType`; caliber tags gate compatibility.

## 8. Magazine & ammo pipeline

Since 1.9 `Magazine_Base.et` carries `SCR_MagazineComponent` (88×, `<- MagazineComponent`), which adds the rules for
repacking magazines. Launcher rounds, rockets, mortar shells and the 25 mm boxes still use `MagazineComponent` (49×).
Both feed the muzzle. Ammo/projectile bases (`Prefabs/Weapons/Core/`):
`Ammo_Bullet_Base`, `Ammo_BulletTracer_Base`, `Ammo_Penetrator_Base`, `Ammo_Spall_Base`,
`Ammo_Rocket_Base`, `Ammo_GrenadeLauncher_Base`, `Ammo_MortarShell_Base`. Ballistics/penetration are
ammo-driven (see BIKI *Weapon Creation/Prefab Configuration* for ammo parameters).

## 9. Colliders

Weapons use two collision layer presets (BIKI): **`Weapon`** (physical interaction) and **`FireGeo`**
(projectile hits **and** inventory-action detection). Colliders `UCX_`/`UBX_` convex for Weapon; a
finer trimesh/`UCX` for FireGeo. Missing in-game actions usually = wrong layer preset.

## 10. Typical modding workflow

Inherit a core base (BIKI: right-click `Rifle_Base.et` → Inherit → `WeaponName_base`), assign the model
to `MeshObject`, set muzzle memory points (`barrel_chamber`/`barrel_muzzle`), choose fire modes, tune
aim modifiers, wire attachment slots, and set the magazine/ammo. See BIKI *Weapon Creation* (Asset
Preparation → Prefab Configuration) and *Weapon Animation*.

## 11. Relationships & sources

- **Cross-refs:** [15_Weapons](README.md), [Turrets](Turrets.md) (mounted weapons reuse this core),
  [18_Inventory](../18_Inventory/README.md), [22_Effects](../22_Effects/README.md) (muzzle/case FX),
  [21_Audio](../21_Audio/README.md), [13_Animation](../13_Animation/README.md),
  [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
- **Sources:** extracted `Rifle_Base.et`, `MuzzleComponent_Base.ct`, `FireMode_*.conf` (local reference);
  BIKI *Weapon Creation* / *Prefab Configuration* / *Optic* / *Collimator*; public Script API
  `WeaponComponent`/`MuzzleComponent`/`SightsComponent`.
