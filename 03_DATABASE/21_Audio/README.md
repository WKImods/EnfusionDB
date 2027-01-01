# 21 — Audio

> Sound: samples (`.wav`) organised by **audio configs** (`.acp`) and played through **sound
> components** on entities, driven by gameplay **signals**. Vanilla 1.9.0.42 ships 19,512 samples + 707 audio
> configs.

> **Deep-dive subpage:** [Audio System](AudioSystem.md) ✅ — `.wav`→`.acp` (sound events)→sound
> components→sound points, modulated by **signals** (`SignalsManagerComponent` 1,525×, shared with
> animation); component families (character/comms/vehicle/weapon/building/…); damage-state & multiphase
> destruction audio; Audio Editor authoring.

**Importance:** Important · **Modding complexity:** Intermediate · **Learning difficulty:** Medium
**Performance impact:** medium (voices, streaming) · **Depends on:** [05 Components](../05_Components/),
[10 Materials](../10_Materials/) (`.gamemat` surfaces) · **Used by:** weapons, vehicles, characters, world.

---

## What it is
The audio system plays `.wav` samples selected and shaped by `.acp` **audio configs** (variation,
volume, distance, randomisation) via **sound components** on entities, reacting to game state through
**signals**.

## Why it exists
- Decouple raw samples from playback logic: an `.acp` picks/varies samples and sets falloff so the same
  event sounds natural and non-repetitive.
- Reuse one audio system for gunshots, engines, footsteps, voices and ambience.

## How it works

### Samples & configs
- **`.wav`** — the raw samples (19,512).
- **`.acp`** — an **audio config**: groups samples with variation, gain, distance attenuation, and
  event mapping. Prefabs reference `.acp`s (e.g. `Weapons_Rifles_SVD_Shot.acp`,
  `Weapons_..._Handling.acp`, pickup/drop configs) rather than raw `.wav`.

### Sound components (this DB, by usage)
Number: prefabs that name the component themselves.
- **`SCR_SoundDataComponent`** (126) — the generic entity sound data/emitter.
- **`SoundComponent`** (110) / **`StaticSoundComponent`** (72) — engine emitters (dynamic/static).
- **`WeaponSoundComponent`** (51), **`SCR_VehicleSoundComponent`** (26), **`CharacterSoundComponent`**,
  **`SCR_BuildingSoundComponent`** (84), **`SCR_CommunicationSoundComponent`** (99, radio/voice).

### Signals (the driver)
Audio is driven by the **signals** system (`SignalsManagerComponent` / `SignalsSourceAccess` seen on
weapons): gameplay values (RPM, speed, fire) become signals the audio config maps to sample selection/
parameters — e.g. engine pitch by RPM, weapon tail by environment.

### Surfaces & impacts
Footsteps and bullet impacts come from the **`.gamemat`** surface ([10 Materials](../10_Materials/)),
not the visual material — a wood surface plays wood footsteps/impacts.

## Typical modding workflow
1. Import `.wav` samples; build an **`.acp`** grouping them with variation, gain and distance falloff.
2. Add the right **sound component** to your prefab (weapon/vehicle/character/static).
3. Reference the `.acp` from the component; map gameplay to it via **signals** where dynamic.
4. Ensure surfaces have correct `.gamemat`s for footsteps/impacts.

## Engine limitations / notes
- Reference **`.acp` configs**, not raw `.wav`, so variation/attenuation apply.
- Dynamic audio (engines, movement) needs **signals** wired, or it won't respond to gameplay.
- Footstep/impact audio depends on `.gamemat` — a missing surface config gives wrong/no sound.
- Voice/streaming/voice-count budgets matter in crowded scenes.

## Can it be safely modified? / Inheritance preferred?
Ship your **own** `.wav`/`.acp` and reference them; reuse vanilla `.gamemat` surfaces. Audio is data +
components — compose, don't fork.

## Real vanilla example
`Rifle_SVD_base.et` references `Weapons_Rifles_SVD_Shot.acp` / `…_Handling.acp` and carries a
`WeaponSoundComponent` + `SignalsManagerComponent` — shot/handling audio selected by signals, the
standard weapon audio wiring.

---
_Sources: `02_INDEX\catalog.db` (sound components); `Rifle_SVD_base.et` `.acp` references; `Sounds/` tree._
