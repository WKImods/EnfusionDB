# Animation System — deep-dive

> How things move: raw **clips** (`.anm`) are blended by an **animation graph** (`.agr`, a state
> machine) driven by **animation variables/signals**, instanced onto an entity (`.asi`), and applied by
> animation components — plus **procedural animation** for computed motion (wheels, tracks, suspension,
> recoil). Riders **inject** their graph into a parent (driver → vehicle).

**Importance:** Very Important · **Modding complexity:** Expert · **Status:** ✅ complete
**Scale in 1.9.0.42:** `.anm` **12,869** clips · `.agr` **127** graphs · `.asi` **237** instances.
**Usage in 1.9.0.42 (prefabs that have it, inherited included):** `AnimationVariable` **599**, `CharacterHeadingAnimComponent`
**375**, `SCR_CharacterAnimationComponent` **352**, `VehicleAnimationComponent` **301**, `CarProcAnimComponent`
**209**, `WeaponAnimationComponent` **156**, `ProcAnimComponent` **123**. **Verified from:** class hierarchy,
extracted vehicle anim wiring, BIKI animation pages.

---

## 1. The pipeline

```
.anm clips (12,869)  ──►  .agr animation graph (127, state machine: states + blends + transitions)
                              ▲ driven by
                     Animation Variables / Signals  (AnimationVariable 449×, *_MultiSignal)
                              │ instanced as
                          .asi instance (237)  ──►  bound to an entity via an animation component
```

- **Clip (`.anm`)** — a single animation (a reload, a walk cycle, a door open). 12,869 in vanilla.
- **Animation graph (`.agr`)** — a **state machine** that selects/blends clips based on variables
  (speed, stance, aim). 127 graphs (one per major archetype: character, each vehicle family, weapon…).
- **Instance (`.asi`)** — a graph bound to a specific entity/skeleton (the "AnimInstance").
- **Variables/Signals** — gameplay values that drive the graph (e.g. `engineRPM`, `AimTurnTurret`,
  stance) via `AnimationVariable`/`AnimationVariableInt`/`AnimationVariableMultiSignal`.

## 2. Component families

| Component | Used by | Role |
|---|---|---|
| `SCR_CharacterAnimationComponent` | 352 | character body animation graph |
| `CharacterHeadingAnimComponent` | 375 | torso heading (aim direction) |
| `VehicleAnimationComponent` | 301 | vehicle graph + **injection** (rider anims) |
| `WeaponAnimationComponent` | 156 | weapon animation (reload/fire/sway) |
| `BaseItemAnimationComponent` → `CompartmentAnimationComponent` (65), `FlagAnimationComponent` (30), `MagazineAnimationComponent` (39), `GadgetAnimationComponent`, `MortarAnimationComponent` | — | item/attachment animation |
| `AnimationPlayerComponent` | 18 | plays a specific animation |

## 3. Procedural animation (computed, not keyframed)

For continuous, physics-linked motion, Enfusion uses **procedural animation** instead of clips:
`BaseProcAnimComponent → ProcAnimComponent (118×) → VehicleProcAnimComponent (30) → CarProcAnimComponent
(209×)`, parameterised by `ProcAnimParams` (281×), ticked by `ProcAnimSystem` (a GameSystem), authored in
the **Procedural Animation Editor** (`ProcAnimEditor`). This drives wheel/road-wheel spin, **track band
scrolling** (tracked vehicles), suspension travel, and similar — exactly the piece the WIP
[tracked](../14_Vehicles/TrackedVehicles.md) system needs.

## 4. Injection (rider → parent)

`AnimationAttachmentInfo` (609×) injects one entity's animation graph into another. On vehicles the
driver/gunner's graph is injected with `BindingName "Vehicle"` (seen in `TrackedVehicle_Base.et`:
`AnimInjection { AnimGraph …; AnimInstance "Player_Wheeled_UAZ.asi"; BindingName "Vehicle" }`), so the
character animates correctly for the seat.

## 5. IK & attachments

`AnimationIKTargetInfo` (43×) provides inverse-kinematics targets (e.g. hands on a steering wheel or
weapon foregrip). Attachment/memory points (from the weapon/character docs) tie models to the graph.

## 6. Authoring workflow

- **Clips:** created/imported via the **Enfusion Blender Tool (EBT)** (`.anm`).
- **Graphs:** built in the **Animation Editor** (`.agr`) — states, blend spaces, transitions, variables.
- **Instances:** bound to a skeleton (`.asi`).
- **Procedural:** the **Procedural Animation Editor** for computed motion.
- Wire graph variables to gameplay **signals** so movement reflects state.

## 7. Real examples

- **Vehicle:** `Assets/Vehicles/Wheeled/workspaces/Vehicles_Wheeled_Graph.agr` + `Player_Wheeled_UAZ.asi`
  (the tracked base currently reuses the wheeled graph — a WIP marker). The UAZ-469 has a graph of its own
  (`Assets/Vehicles/Wheeled/UAZ469/workspaces/UAZ.agr`).
- **Character:** `SCR_CharacterAnimationComponent` + character anim graph, driven by movement/stance.
- **Weapon:** `WeaponAnimationComponent` (reload/fire animations tied to the muzzle/fire modes).

## 8. Relationships & sources

- **Cross-refs:** [13_Animation](README.md), [16_Characters](../16_Characters/CharacterCore.md),
  [14_Vehicles](../14_Vehicles/TrackedVehicles.md) (proc-anim tracks), [15_Weapons](../15_Weapons/WeaponCore.md),
  [12_Models](../12_Models/README.md) (skeleton/bones), [21_Audio](../21_Audio/README.md) (anim-driven sound),
  [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
- **Sources:** class hierarchy + extracted vehicle anim wiring (local reference); BIKI *Animation Editor*
  / *Animation* pages, *Introduction to Animation Workshop*; public Script API animation classes.
