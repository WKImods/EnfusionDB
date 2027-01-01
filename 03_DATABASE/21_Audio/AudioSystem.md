# Audio System — deep-dive

> How the game sounds: `.wav` samples are packaged into `.acp` **audio projects** that define named
> **sound events**; typed **sound components** play those events at **sound points**; and **signals**
> (RPM, speed, damage state) continuously **modulate** them. Signals are the same mechanism that drives
> animation — audio and motion stay in sync.

**Importance:** Very Important · **Modding complexity:** Advanced · **Status:** ✅ complete
**Scale in 1.9.0.42:** `.wav` **19,512** samples · `.acp` **707** audio projects.
**Usage in 1.9.0.42 (prefabs that have it, inherited included):** `SignalsManagerComponent` **1,525**, `SCR_SoundDataComponent`
**1,131**, `SCR_AudioSourceConfiguration` **1,709**, `SoundPointEventInfo` **412**, `CharacterSoundComponent`
**352**, `SCR_BuildingSoundComponent` **285**, `SoundComponent` **221**, `SCR_VehicleSoundComponent` **209**,
`WeaponSoundComponent` **183**. **Verified from:** class hierarchy, extracted vehicle sound wiring, BIKI
audio pages. The export does not copy `.acp` files: event names that only occur there (`SOUND_*`) come from BIKI and from
an older game version (July 2026).

---

## 1. The pipeline

```
.wav samples (19,512)  ──►  .acp audio project (707: sound events, banks, mixing)
                                    │ referenced by
                        SCR_AudioSourceConfiguration (1,709) / SCR_SoundDataComponent (1,131)
                                    │ played by
                        Sound components  ──►  SoundPointEventInfo (412, positional emitters)
                                    ▲ modulated by
                        Signals (SignalsManagerComponent 1,525×: RPM, speed, damage state, …)
```

- **Sound event** — a **string identifier** (e.g. `SOUND_RELOAD`, `SOUND_ENGINE_RATTLE_LP`,
  `SOUND_BODYFALL`). Defined by naming a sound node in an `.acp`; triggered from code/components by the
  same name (BIKI *Audio: Sound Events*).
- **`.acp`** — an Enfusion audio project bundling events + `.wav` banks + mixing.
- **Sound point** (`SoundPointEventInfo`, 408×) — a positional emitter on the model (e.g. per-wheel
  `L_01/R_01`, exhaust, muzzle).

## 2. Signals — the driving mechanism

`SignalsManagerComponent` (1,525×) is the most-used audio component. **Signals** are named gameplay
values that modulate sounds in real time. Signal data sources: `SCR_HitZoneStateSignalData` (237×, damage
state → damaged-engine/gearbox layers), `SCR_BoneSpeedSignalData` (34×, movement speed), analog-gauge
multi-signals (140×). The **same signals also drive animation** (`AnimationVariableMultiSignal`) — audio
and motion share the signal bus.

## 3. Sound component families

`BaseSoundComponent <- GenericComponent` → `SoundComponent` → typed:

| Component | Used by | For |
|---|---|---|
| `CharacterSoundComponent` / `SCR_CharacterSoundComponent` | 352 / 34 | footsteps, foley, body falls |
| `SCR_CommunicationSoundComponent` | 378 | breathing, voice, comms, hit/death vocals |
| `SCR_VehicleSoundComponent` | 209 | engine/wheel/wind/destruction (multi-`.acp`) |
| `WeaponSoundComponent` | 183 | fire/dry/reload |
| `SCR_BuildingSoundComponent` | 285 | doors, structure sounds |
| `StaticSoundComponent` | 155 | ambient/static emitters |
| `SCR_ShellSoundComponent` | 46 | rounds/shells in flight |
| `RadioBroadcastSoundComponent`, `LongRangeSoundComponent`, `SCR_HelicopterSoundComponent` (30), `SCR_BellSoundComponent`, `AnimalSoundComponent` | — | radio / distant fire / heli / misc |

## 4. Damage & destruction audio

Damage-state **signals** (from `GetHitZoneStateSignalData`) mix in damaged layers: engine
`SOUND_ENGINE_RATTLE_LP`/`SOUND_TIMING_BELT`/`SOUND_BACK_FIRE`, gearbox `SOUND_VEHICLE_GEARSHIFT`, flat
tyres, heli rotor damage; smoke/fire via `EngineFireState`/`SuppliesFireState` (BIKI *Audio: Vehicle
Damage*). Multiphase destruction plays break/impact sounds selected by **material enums**
(`SCR_EMaterialSoundTypeBreak`) from a destruction `.acp` (BIKI *Audio: Multiphase Destruction*).

## 5. Real examples

- **Vehicle** (`TrackedVehicle_Base.et`): `SCR_VehicleSoundComponent` references 6 `.acp` (wind,
  destruction ×2, multiphase destruction, water, support stations) and per-wheel `VehicleWheelSound`
  points `L_01/L_02/R_01/R_02`.
- **Weapon:** `WeaponSoundComponent` — `SOUND_DRY`, `SOUND_RELOAD`, fire (on `BaseMuzzleComponent`).
- **Character:** `SOUND_BODYFALL`, breathing (`SOUND_BREATH_*`), water enter/exit.

## 6. Authoring workflow

Build/modify sounds in the **Enfusion Audio Editor** (`.acp`): define sound events, assign `.wav` banks,
set mixing/attenuation, and expose **signals** so gameplay state modulates playback. Add the right sound
component to the entity and place sound points on the model. (BIKI *Modding Boot Camp #7 — Audio*.)

## 7. Relationships & sources

- **Cross-refs:** [21_Audio](README.md), [24_Misc](../24_Misc/DamageDestruction.md) (damage-state signals),
  [13_Animation](../13_Animation/AnimationSystem.md) (shared signal bus), [14_Vehicles](../14_Vehicles/README.md),
  [15_Weapons](../15_Weapons/WeaponCore.md), [16_Characters](../16_Characters/CharacterCore.md),
  [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
- **Sources:** extracted vehicle sound wiring, class hierarchy (local reference); BIKI *Audio: Sound
  Events*, *Audio: Vehicle Damage*, *Audio: Multiphase Destruction*, *Modding Boot Camp #7 (Audio)*.
