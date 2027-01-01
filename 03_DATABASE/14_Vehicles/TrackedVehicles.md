# Tracked Vehicle Systems — exhaustive reference

> Everything currently knowable about **tracked vehicles** in Arma Reforger / Enfusion: the physics
> simulation, the differential-steering track model, the controller, required bones / memory points /
> colliders, animation, sound, damage, networking, AI, the import rules — and **exactly what is
> missing / work-in-progress (WIP)**.

**Importance:** Advanced · **Modding complexity:** Expert · **Status:** ⚠ **WIP / incomplete in vanilla**
**Verified from:** extracted vanilla 1.9.0.42 (`01_RAW/extracted`), public Script API, BIKI
(see [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md)). Every value below is cited to a real file. Names that only occur inside
animation graphs and sound projects (§8, §9) come from BIKI and from an
older game version (July 2026), because the export does not copy those file types.

---

## 0. TL;DR — is it usable?

The **engine** fully supports tracked vehicles (a dedicated `VehicleTrackedSimulation`, a
`TrackedControllerComponent`, a `NwkTrackedMovementComponent`, and a base prefab). **But vanilla ships
only a bare scaffold** and **no finished tracked vehicle, no tracked model/skeleton, and an incomplete
simulation config.** That is *why* no mod builds cleanly on it and why it is under-documented. A modder
**can** build a tracked vehicle, but must supply the parts vanilla left out (§13). This page documents
both what exists and every gap.

## 1. Evidence of WIP status (verified)

| Observation | Evidence (extracted / indexed) |
|---|---|
| Only **4 files** in the entire game reference the tracked stack | `Prefabs/Vehicles/Core/TrackedVehicle_Base.et`, `…/Components/VehicleTrackedSimulation_Base.ct`, `Configs/Systems/Persistence/Configuration/Vehicle/Tracked.conf` and the list `Vehicles.conf` that includes it |
| **No prefab inherits** `TrackedVehicle_Base.et` | catalog: 0 children; only `Tracked.conf` references it |
| **No tracked model assets** | `Assets/Vehicles/` contains only `Generic`, `Helicopters`, `Wheeled` — no `Tracked/` |
| Tracked **sim config has no wheels/suspension** | `VehicleTrackedSimulation_Base.ct` has **no `Axles`/`Wheel`/`Suspension`/`WheelPositions`** (the wheeled template does) |
| Tracked **engine block has no RPM values** | tracked `Engine { Output "Clutch" }` only; wheeled has `RpmIdle 850 RpmRedline 6000 RpmMax 7000` |
| Base **reuses wheeled assets** | anim graph `Vehicles_Wheeled_Graph.agr`, HUD `VehicleHUD_wheeled.layout`, `SCR_WheeledDamageManagerComponent`, only 4 wheels |
| Persistence **reuses car serializers** | `Tracked.conf` uses `CarControllerComponentSerializer`, `AICarMovementComponentSerializer` |

> **Conclusion:** tracked = engine-ready, content-empty scaffold. Treat vanilla values as placeholders.

## 2. Architecture & class families

```
Input (player/AI) ─► SCR_TrackedControllerComponent ─► VehicleTrackedSimulation ─► RigidBody + ground raycasts
                                     ▲                          │ (track speeds, RPM, gear)
                        ControllersManagerComponent             ├─► NwkTrackedMovementComponent ─► clients
                                                                └─► CarProcAnim/VehicleAnimation ─► wheel/track visuals
```

- **Simulation family:** `GameComponent → VehicleBaseSimulation → { VehicleWheeledSimulation,`
  `VehicleWheeledSimulation_SA_B, VehicleTrackedSimulation, VehicleHelicopterSimulation,`
  `VehicleFixedWingSimulation }`. (Component templates in `Prefabs/Vehicles/Core/Components/`.)
- **Controller family:** `CompartmentControllerComponent → BaseVehicleControllerComponent →`
  `VehicleControllerComponent → TrackedControllerComponent → SCR_TrackedControllerComponent`.
- **Network:** `NwkMovementComponent → NwkTrackedMovementComponent`.
- **API (public):** `VehicleTrackedSimulation` has 48 methods of its own plus 13 inherited ones, incl. `SetInputs(steer, throttle)` /
  `GetInputs(out steer, out throttle)`, `SetThrottle/GetThrottle`, `SetBreak(in, hb)/GetBrake`,
  `SetClutch/GetClutch`, `GetGear`, and `ForceEnableSimulation()` — **cinematics only**. Note tracked uses a
  **steer** input (differential), not the wheeled `SetSteering`.

## 3. How track behavior is determined (the tracked physics model)

Tracked steering is **skid / differential steering**: the engine's power is split between the two
tracks; turning is produced by driving one track faster/slower (or braking one side). This is encoded
by:

- **`Differential TripleDifferential`** — the tracked-specific power split (left track / right track /
  steering). Wheeled vehicles instead use per-axle `Open`/`LSD` differentials. *(Class-level params are
  not exposed in the base .ct; confirm in Workbench.)*
- **`V2Friction*` track friction model** (replaces the wheeled Pacejka tyre model):
  - `V2FrictionBaseLng 0.95` — base longitudinal (forward) friction of the track.
  - `V2FrictionBaseLat 2` — base lateral (sideways) friction — high, so tracks resist sliding sideways.
  - `V2FrictionSurfaceLat NonTread` — lateral surface friction class (`NonTread` = track, not tyre tread).
  - `V2FrictionSteerFactorCurve` (spline, values `1 → 0.2`) — how steering scales friction vs steer input.
  - `V2FrictionSteerFactorLngCurve` (spline, values `1, 0, 1`) — longitudinal steer-factor over range.
- Contact with ground is via **raycasts** on layer `RaycastLayer "VehicleCast"`; water via
  `LiquidsLayers "Liquids"`.
- `Aerodynamics { ReferenceArea 3 }`.

*(All values from `Prefabs/Vehicles/Core/Components/VehicleTrackedSimulation_Base.ct`.)*

## 4. Simulation config — what tracked HAS vs what it is MISSING

The full authoritative config surface is documented for the wheeled sim (BIKI *Vehicle: Wheeled
Simulation*); tracked mirrors the powertrain part but **omits the running-gear part**.

| Config block | Wheeled (`VehicleWheeledSimulation_Base.ct`) | Tracked (`VehicleTrackedSimulation_Base.ct`) |
|---|---|---|
| Engine | `RpmIdle 850 RpmRedline 6000 RpmMax 7000 Output "Clutch"` | ⚠ `Output "Clutch"` only — **no RPMs** |
| Clutch → Gearbox | present | present |
| Gearbox | `Forward {4} Reverse 4` | `Forward {4} Reverse 4` |
| Differential | per-axle `Open`/`LSD` | **`TripleDifferential`** (tracked) |
| **Axles / Wheel / Suspension** | **full** (`Axle{Suspension…, Wheel…, WheelPositions…}`) | ❌ **ABSENT** |
| **WheelPositions → PivotID** | `Wheel_L01→"v_wheel_l01"`, `Wheel_R01→"v_wheel_r01"`, … | ❌ **ABSENT** |
| Friction model | Pacejka tyre (Longitudinal/Lateral/Aligning) + `Tyre` | **V2Friction** (track) |
| Aerodynamics | `ReferenceArea` + drag coeff | `ReferenceArea 3` |
| RaycastLayer | `"Vehicle"` | `"VehicleCast"` |

**Verified nuances (1.9.0.42, from the real `.ct` text):**
- `Differential TripleDifferential "{663757C64F4BFDDD}"` ships with an **empty body**. That GUID is a
  *local inline* id (`resolve_guid` → NOT_FOUND: it is **not** a shared resource), and `TripleDifferential`
  is **not a script API class** → it is engine-side with **no config-exposed fields**. Conclusion: a tracked
  build leaves this block empty and inherits engine defaults — there is nothing to "fill in" here.
- **Steering is done by the two V2Friction steer-factor curves, not the differential block:**
  `V2FrictionSteerFactorCurve` (knots `{0 1}` → values `{1 0.2}`) and `V2FrictionSteerFactorLngCurve`
  (knots `{0 0.5 1}` → values `{1 0 1}`) are present in the real tracked `.ct`. Tune these for pivot feel.
- **Tracked running-gear rule:** when you add the (absent) `Axles`, use the *identical* wheeled grammar but
  **omit `Suspension.MaxSteeringAngle`** — a track never turns its road wheels (wheeled sets `25` on the
  steer axle; tracked steers only via the differential).

**Full wheeled config reference** (applies to what a tracked build must also provide — road wheels,
suspension, brakes): Engine (MomentOfInertia, MaxPower kW, MaxTorque Nm, PowerRPM, TorqueRPM,
Idle/Redline/Max RPM, braking torque), Clutch (MaxTorque ≈ 1.6×MaxTorque), Gearbox (reverse ratio,
forward-ratio array, efficiency), Differential (Open/LSD, ratio/final-drive, anti-slip), Axle
(TorqueShare summing to 1, HasHandbrake), Suspension (MaxSteeringAngle°, spring force/mm, compression &
relaxation damper, MaxTravelUp/Down m), Wheel (Radius m, reduction ratio, mass kg, BrakeTorque Nm),
Tyre (bumpiness, longitudinal/lateral grip, thread ratio), Swaybar (anti-roll N), WheelPositions
(bind each wheel → bone PivotID), Inertia override, Aerodynamics, Pacejka tyre model, RaycastLayer
`"Vehicle"`, RigidBody + Center-of-Mass (set high for weight transfer). *(BIKI: Vehicle: Wheeled
Simulation.)*

## 5. The controller — `SCR_TrackedControllerComponent` (real vanilla values)

From `TrackedVehicle_Base.et`:

| Property | Value | Meaning |
|---|---|---|
| `MaxStartupTime` | 0.6 | failsafe engine-start time (s) |
| `MaxStartupAttempts` | 10 | max stuck startup loops |
| `EngineStartupChance` | 100 | % chance each attempt starts the engine |
| `MaxLightsTime` | 1 | max light-toggle time (s) |
| `ShutdownTime` | 600 | systems auto-off after shutdown (s) |
| `SteeringForwardSpeed` | `{19 1.1  100 0.02}` | pairs [km/h, steering speed] — turn rate falls off with speed |
| `SteeringCenterSpeed` | `{19 1.1  60 1.8}` | recenter speed pairs |
| `BrakingCurve` | `{0.3 0.7  0.6 1.4  1 2.1}` | brake application curve |
| `RpmSmoothing` | 0.95 | RPM filter |
| `Latency` | 0.1 | input latency (s) |
| `SteeringFactorUpshift` / `Downshift` | 0.1 / 0.05 | steering influence during shifts |

The controller is the tracked analogue of `SCR_CarControllerComponent` (BIKI documents the car
controller's General/Steering/Throttle/Brake/Engine/Clutch/Shifting parameter groups).

## 6. Wheels, contact points & PivotID naming (bones / memory points)

- **Contact points are road wheels**; the visible track is a **procedural overlay** over them
  (`CarProcAnimComponent`), not simulated track links.
- **Naming convention (verified in the wheeled template):** each wheel slot binds to a model bone via
  `PivotID`. Names are **`v_wheel_l01`, `v_wheel_r01`, `v_wheel_l02`, `v_wheel_r02`, …** — prefix
  `v_`, `wheel`, side `l`/`r`, two-digit index. Sound points and hit-zone wheel names mirror these as
  `L_01/R_01/…` with `m_iWheelId 0..3` (L01=0, R01=1, L02=2, R02=3).
- **A tracked vehicle** needs these road-wheel bones **plus** the track-specific bones (drive sprocket,
  idler, return rollers, and the track segments the proc-anim scrolls). Vanilla defines **none** of
  these for tracked — the base only carries the 4 car wheels. Exact track-bone names are **not
  established in vanilla** → **open/WIP** (follow the `v_wheel_lNN/rNN` pattern for road wheels; track
  and sprocket bone names must be created and wired manually — confirm what the proc-anim expects in
  Workbench).

## 7. Colliders & physics geometry (engine-wide naming rules)

Collider/geometry meshes use engine FBX-name prefixes (from BIKI *…/Asset Preparation*), applied to
vehicles too:

| Prefix | Collider type |
|---|---|
| `UBX_` | Box |
| `UCX_` | Convex hull |
| `USP_` | Sphere |
| `UCL_` | Cylinder |
| `UCS_` / `UTM_` | Capsule / Triangle-mesh |
| `OCC_` | Occluder (not a collider) |
| `_LODx` | Level-of-detail suffix |

- The **physics body** is `RigidBody` (`LinearDamping 0.019` on the base) built from the model's
  collision/ModelGeometry; a **FireGeo** LOD handles hit detection.
- **Physics layers:** ground contact raycasts use `"VehicleCast"`; AI collision uses preset
  `"BasicVehicleObstacles"` (`AICarMovementComponent`); water uses `"Liquids"`.
- A tracked hull typically needs a convex/box hull collider (`UCX_`/`UBX_`) plus separate colliders
  for the running gear as the design requires.

## 8. Animation (⚠ reuses wheeled — WIP)

`VehicleAnimationComponent` on the tracked base:
- `AnimGraph "Assets/Vehicles/Wheeled/workspaces/Vehicles_Wheeled_Graph.agr"` — **the wheeled graph**.
- `AnimInstance "Prefabs/Vehicles/Core/Vehicles_Base_Empty.asi"`.
- `AnimInjection { AnimGraph <wheeled graph>; AnimInstance "…/Player_Wheeled_UAZ.asi"; BindingName "Vehicle" }`.
- `AutoVariablesBind 1`, `ResetOnDeactivation 1`, `DeactivationDelay 2`.
- `CarProcAnimComponent` drives procedural wheel/track motion.

**Required for tracked animation (what a real tracked model needs):** a skeleton with road-wheel bones
(`v_wheel_*`), sprocket/idler/return-roller bones, and scrolling track geometry the proc-anim animates;
plus vehicle animation commands the character uses to enter/operate it. BIKI *Animation Editor: Vehicle
Action Commands* documents the interaction layer: `CMD_Vehicle_GetIn/GetOut`, `CMD_Vehicle_GearSwitch`,
`CMD_Vehicle_Engine_StartStop`, `CMD_Lights`, `SeatPositionType` (Driver/Commander/Gunner/…), and pedal
variables `VehicleThrottle`/`VehicleClutch` (float 0–1) and `VehicleBrake` (bool). **Vanilla ships no
tracked-specific animation graph** → this is a required, missing piece.

## 9. Sound

`SCR_VehicleSoundComponent` references six `.acp` sound projects (wind, destruction ×2, multiphase
destruction, water interactions, support stations) and defines **per-wheel sound points**
`VehicleWheelSound L_01/L_02/R_01/R_02` with `SoundPointInfo`. Vehicle audio is signal-driven
(engineRPM, fuel, damage states). BIKI *Audio: Vehicle Damage*: engine/gearbox/wheel damage mix in
`SOUND_ENGINE_RATTLE_LP`, `SOUND_TIMING_BELT`, `SOUND_VEHICLE_GEARSHIFT`, flat-tyre wheel sounds, and
smoke/fire signals (`EngineFireState`, `SuppliesFireState`). A tracked vehicle would additionally want
track-specific rolling/squeak sounds (not present in vanilla).

## 10. Damage (shared car damage manager)

`SCR_WheeledDamageManagerComponent` (note: **wheeled** manager reused) with hit zones:

| Hit zone | Class | Config |
|---|---|---|
| `Hull` | `SCR_FlammableHitZone` | MaxHealth 2000 + `SCR_DestructionBaseHandler` |
| `Engine`, `Engine_01` | `SCR_EngineHitZone` | 300 HP, IgnoreExplosions, thresholds 0.7/0.4/0.2; `Engine.conf` |
| `Gearbox`, `Gearbox_01` | `SCR_GearboxHitZone` | 300 HP; `Gearbox.conf` |
| `Wheel_L01/L02/R01/R02` | `SCR_WheelHitZone` | `Wheel.conf`, `m_iWheelId 0/2/1/3` |

`m_fVehicleDestroyDamage 2857.86`. HUD damage via `SCR_HitZoneInfo`/`SCR_EngineHitZoneInfo`/etc. A real
tank would need track/hull-specific hit zones (e.g., track-break) not modelled here.

## 11. Network synchronization

`NwkTrackedMovementComponent` (← `NwkMovementComponent`) replicates tracked movement authoritatively
(server-authoritative model → [20_Networking](../20_Networking/README.md)). Persistence via
`Tracked.conf` (which, tellingly, reuses `CarControllerComponentSerializer` +
`AICarMovementComponentSerializer`).

## 12. AI interaction

`AICarMovementComponent` (`MaxSteeringChangeS 4`, collision preset `"BasicVehicleObstacles"`) lets AI
drive it — again the **car** AI movement component, shared, not tracked-specialised.

## 13. Import workflow & rules (to build a real tracked vehicle)

1. **Model & orient** the FBX: everything points **+Y (Blender/3ds Max)** / **+Z (Maya)**
   (BIKI *FBX Import* / *Asset Preparation*).
2. **Split** hull, turret, road wheels, sprockets/idlers, and track geometry into logical objects.
3. **Skeleton / bones & memory points:** road-wheel bones `v_wheel_lNN`/`v_wheel_rNN`; add sprocket/
   idler/return-roller and track bones (naming not fixed by vanilla — document your own and wire the
   proc-anim). Verify positions in Resource Browser → *Bones* tab.
4. **Colliders / LODs / FireGeo:** add `UCX_`/`UBX_` hull colliders, `_LODx` LODs, a FireGeo LOD.
5. **Prefab:** inherit from `Prefabs/Vehicles/Core/TrackedVehicle_Base.et`; assign the model.
6. **Simulation config:** on `VehicleTrackedSimulation`, fill the **missing** parts — engine RPMs,
   the road-wheel `Axles`/`Wheel`/`Suspension`/`WheelPositions` (bind to your `v_wheel_*` bones),
   `TripleDifferential`, and tune the `V2Friction*` curves.
7. **Controller:** tune `SCR_TrackedControllerComponent` steering/braking curves.
8. **Animation:** ideally author a tracked anim graph (vanilla reuses wheeled); wire proc-anim to track
   geometry; set up get-in/out and pedal commands.
9. **Hit zones, sound, dust, HUD:** adapt for track count and layout.
10. **Test:** contact, differential steering, replication with a second client, AI driving.

> **Rule:** inherit `TrackedVehicle_Base.et`; never edit the vanilla base in place. Local reference
> only — do not redistribute vanilla files (see [00_META/LEGAL](../../00_META/LEGAL/BI_TERMS.md)).

## 14. What is missing / WIP (checklist)

- [ ] **No finished tracked vehicle prefab** (nothing inherits the base).
- [ ] **No tracked model/skeleton assets** (`Assets/Vehicles/Tracked` absent).
- [ ] **Sim config lacks running gear** — no `Axles`/`Wheel`/`Suspension`/`WheelPositions`.
- [ ] **Engine block lacks RPM values** in the tracked template.
- [ ] **No tracked animation graph** — base uses the wheeled graph + UAZ player instance.
- [ ] **Wheeled HUD, wheeled damage manager, car serializers** reused — not track-specialised.
- [ ] **Track-bone naming convention not established** by vanilla.
- [ ] **No track-specific hit zones** (e.g., throw-a-track), sounds, or dust. The base has no
      `SCR_VehicleDustPerWheel`, the wheeled base has one.
- [ ] `TripleDifferential` class parameters not exposed in the base config.

## 15. What CAN be used today

- The **engine simulation** (`VehicleTrackedSimulation`) and its full input API are functional.
- The **base prefab, sim template, controller, and network component** are a valid starting scaffold —
  inherit and complete them.
- The **wheeled simulation reference** (§4) is the template for the running-gear config you must add.
- The **naming/collider/import conventions** (§6–§7, §13) are engine-wide and reliable.

## 16. Important files / classes

| Path / class | Role |
|---|---|
| `Prefabs/Vehicles/Core/TrackedVehicle_Base.et` | The (only) tracked base prefab |
| `Prefabs/Vehicles/Core/Components/VehicleTrackedSimulation_Base.ct` | Tracked simulation config template |
| `Configs/Systems/Persistence/Configuration/Vehicle/Tracked.conf` | Tracked persistence rule (reuses car serializers) |
| `VehicleTrackedSimulation` / `…Class` | Engine tracked physics (API: steer+throttle, clutch, brake, gear) |
| `SCR_TrackedControllerComponent` / `TrackedControllerComponent` | Input → simulation controller |
| `NwkTrackedMovementComponent` | Tracked movement replication |
| `TripleDifferential` | Tracked power-split differential |
| `SCR_WheeledDamageManagerComponent`, `SCR_WheelHitZone`, `SCR_EngineHitZone`, `SCR_GearboxHitZone` | Damage (shared with cars) |
| `CarProcAnimComponent`, `VehicleAnimationComponent` | Procedural + graph animation |
| `Prefabs/Vehicles/Core/Components/VehicleWheeledSimulation_Base.ct` | Reference for the running-gear config tracked lacks |

## 17. Notes & sources

- **Cross-refs:** [14_Vehicles](README.md), [20_Networking](../20_Networking/README.md),
  [21_Audio](../21_Audio/README.md), [22_Effects](../22_Effects/README.md),
  [13_Animation](../13_Animation/README.md), [24_Misc](../24_Misc/README.md) (damage),
  [12_Models](../12_Models/README.md) (bones/colliders), [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
- **Official sources cross-checked:** *Vehicle: Wheeled Simulation* (full config reference), *Car
  Creation* (+ *Asset Preparation*, *Simulation Configuration*), *Car Modding*, *Audio: Vehicle
  Damage*, *Animation Editor: Vehicle Action Commands*, *FBX Import*; public Script API
  `VehicleTrackedSimulation` / `VehicleWheeledSimulation`.
- **Every extracted value** above is quoted from `TrackedVehicle_Base.et`,
  `VehicleTrackedSimulation_Base.ct`, `VehicleWheeledSimulation_Base.ct`, or `Tracked.conf` for local
  reference; vanilla files are never redistributed.
