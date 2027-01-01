# Damage & Destruction System — deep-dive

> How everything takes damage and breaks: a **damage manager** holds **hit zones**; incoming damage is
> applied as data-oriented **damage effects** (bullet/blast/bleeding/…) evaluated server-side; and
> destructible objects transition through **multiphase destruction**. Cross-cutting — used by
> characters, vehicles, buildings, and props alike.

**Importance:** Critical · **Modding complexity:** Advanced→Expert · **Status:** ✅ complete
**Usage in 1.9.0.42 (prefabs that have it, inherited included):** `SCR_DestructionMultiPhaseComponent` **6,791**,
`SCR_DamagePhaseData` **2,182**, `SCR_DestructibleBuildingComponent` **841**,
`SCR_DamageManagerComponent` **852**, `SCR_CharacterDamageManagerComponent` **375**,
`SCR_VehicleDamageManagerComponent` **240**. **Verified from:** extracted `DamageManager_Character_Base.ct`,
`TrackedVehicle_Base.et`; BIKI *Damage System* / *Damage Effects* / *Multiphase Destruction*.

---

## 1. Architecture

```
DamageManagerComponent (<- HitZoneContainerComponent)
   ├─ HitZones (health pools with damage states)         ← what can be hit
   ├─ DamageEffects (instant/persistent/dot)             ← what damage does
   │     evaluated by DamageEffectEvaluator (consequences, e.g. bleeding)
   └─ state signals (SCR_HitZoneStateSignalData)         → sound / visuals / HUD

SCR_DestructionMultiPhaseComponent                        ← how objects visually break
```

- Damage is **server-authoritative**: calculated on the server, replicated to clients for effects
  (see [20_Networking](../20_Networking/README.md)).
- Manager hierarchy: `DamageManagerComponent <- HitZoneContainerComponent`;
  `SCR_DamageManagerComponent`; `ExtendedDamageManagerComponent <- SCR_DamageManagerComponent`;
  specialized: `SCR_CharacterDamageManagerComponent`, `SCR_VehicleDamageManagerComponent`,
  `SCR_WheeledDamageManagerComponent`, `SCR_ArmorDamageManagerComponent`.

## 2. Hit zones

`HitZone <- ScriptAndConfig` → `SCR_HitZone`. A hit zone is a **health pool** with **damage-state
thresholds** and optional regeneration. Types:

| Family | Hit zones |
|---|---|
| Base | `SCR_HitZone`, `SCR_DestructibleHitzone`, `SCR_RegeneratingHitZone`, `SCR_ArmorHitZone` |
| Vehicle (`SCR_VehicleHitZone`) | `SCR_EngineHitZone`, `SCR_GearboxHitZone`, `SCR_FlammableHitZone`, `SCR_FuelHitZone`, `SCR_BatteryHitZone`, `SCR_WheelHitZone` |
| Character (`SCR_RegeneratingHitZone`) | `SCR_CharacterHealthHitZone`, `SCR_CharacterBloodHitZone`, `SCR_CharacterResilienceHitZone`, `SCR_CharacterHeadHitZone`, `SCR_CharacterHitZone` (body parts) |

## 3. Character damage (real values, `DamageManager_Character_Base.ct`)

Three special zones + ~16 body parts:
- **`Health` (`SCR_CharacterHealthHitZone`)** — `MaxHealth 100` (overall life).
- **`Blood` (`SCR_CharacterBloodHitZone`)** — `MaxHealth 6000`, regenerates over `m_fFullRegenerationTime 1350`
  s (the bleeding pool; bleeding drains it).
- **`Resilience` (`SCR_CharacterResilienceHitZone`)** — `MaxHealth 100`, fast regen `20` s (shock /
  unconsciousness buffer).
- **Body parts** (`SCR_CharacterHitZone`, each a reusable `.conf`): `Head` (HeadHitZone.conf), `Chest`,
  `Abdomen`, `Neck`, `Hips`, `R/LArm`, `R/LForearm`, `R/LHand`, `R/LThigh`, `R/LCalf`, `R/LFoot` — with
  per-part `MaxHealth`, damage-state thresholds, `m_fBleedingRateScale` (e.g. 10), regeneration.
- `m_fUnconsciousRegenerationScale 0.4` (regen slows while unconscious).

> Body-part hit zones are **composed from reusable `.conf` files** (Head/Arm/Forearm/Hand/Thigh/Calf/Foot
> HitZone.conf) — the same config-composition pattern as vehicles and weapons.

## 4. Vehicle damage (real values)

From `TrackedVehicle_Base.et`: `Hull` (`SCR_FlammableHitZone`, 2000 HP + destruction handler), `Engine`/
`Gearbox` (`SCR_EngineHitZone`/`SCR_GearboxHitZone`, 300 HP, `IgnoreExplosions`, thresholds 0.7/0.4/0.2),
`Wheel_*` (`SCR_WheelHitZone`, per `m_iWheelId`), `m_fVehicleDestroyDamage 2857.86`. Damage-state signals
drive audio (BIKI *Audio: Vehicle Damage*).

## 5. Damage effects (data-oriented)

Damage is delivered as **effects**, and a **`DamageEffectEvaluator`** decides consequences (keeps rules
flexible — e.g. only characters bleed):
- **Instant** (`SCR_InstantDamageEffect`): `SCR_BaseBulletDamageEffect` (116×), blast/explosion
  (`SCR_BaseBlastDamageEffect`, `SCR_BackBlastDamageEffect`), `SCR_BandageDamageEffect` (healing, 30×),
  `SCR_BarbedWireCuttingDamageEffect`, fall (`SCR_FallDamageEffect`/`SCR_AnimatedFallDamageEffect`).
- **Persistent** (`PersistentDamageEffect`) and **DoT** (`SCR_DotDamageEffect`): `SCR_BleedingDamageEffect`,
  poison (`SCR_BatchedPoisonDamageEffects`).
- Projectile/explosion carriers: `ProjectileDamage` (142×), `ExplosionDamageContainer` (64×),
  `BaseExplosionDamage` (34×).
- Clients do not update DoT effects — that logic runs on the server (per BIKI *Damage Effects*).

## 6. Destruction

- **`SCR_DestructionMultiPhaseComponent` (6,791×)** — moves an object through **damage phases**
  (`SCR_DamagePhaseData` 2,182×, `SCR_BaseDestructionPhase` 1,656×), swapping the model and spawning debris,
  particles and sounds at each phase (BIKI *Multiphase Destruction*; a `DestructionManager` entity must
  exist in the world).
- **`SCR_DestructibleBuildingComponent` (841×)** — building destruction.
- **`SCR_DestructionFractalComponent` (37×)** — fractal/shatter destruction (glass etc.).
- Managers: `DestructionManager`, `RegionalDestructionManager` (entities).
- New break/impact sound types are added by extending the relevant enums (e.g.
  `modded enum SCR_EMaterialSoundTypeBreak`).

## 7. State signals

`SCR_HitZoneStateSignalData` (237×) maps hit-zone damage state to **signals** (`GetHitZoneStateSignalData`,
`OnStateChanged`) that drive damaged-engine sounds, smoke/fire (`EngineFireState`, `SuppliesFireState`),
HUD damage indicators, etc.

## 8. Typical modding workflow

- **Make something damageable:** add a damage manager + hit zones (reuse the `.conf` hit zones), set
  `MaxHealth` + damage-state thresholds.
- **Make it break visually:** add `SCR_DestructionMultiPhaseComponent` with damage phases (models/debris/
  FX per phase); ensure a `DestructionManager` is in the world.
- **New damage behavior:** implement a `DamageEffect` and handle consequences in the evaluator.

## 9. Relationships & sources

- **Cross-refs:** [24_Misc](README.md), [16_Characters](../16_Characters/CharacterCore.md),
  [14_Vehicles](../14_Vehicles/TrackedVehicles.md), [22_Effects](../22_Effects/README.md) (debris/FX),
  [21_Audio](../21_Audio/README.md) (damage/destruction sounds), [20_Networking](../20_Networking/README.md),
  [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
- **Sources:** extracted `DamageManager_Character_Base.ct`, `TrackedVehicle_Base.et` (local reference);
  BIKI *Damage System*, *Damage Effects*, *Audio: Multiphase Destruction*, *Audio: Vehicle Damage*; public
  Script API damage classes.
