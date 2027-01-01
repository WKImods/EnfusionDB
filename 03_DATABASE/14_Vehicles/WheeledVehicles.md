# Wheeled Vehicle Simulation — deep-dive

> The complete, production wheeled-vehicle physics stack: engine → clutch → gearbox → differentials →
> axles → suspension → wheels, composed from **reusable `.conf` files**, tuned per vehicle. This is the
> **completion reference** for the WIP [tracked](TrackedVehicles.md) and
> [fixed-wing](FixedWingVehicles.md) systems.

**Importance:** Very Important · **Modding complexity:** Advanced→Expert · **Status:** ✅ complete
**Usage in 1.9.0.42 (prefabs that have it, inherited included):** `VehicleWheeledSimulation` **208 prefabs**;
`SCR_CarControllerComponent` **208**. **Verified from:** extracted vanilla (UAZ-469 + core configs),
public Script API, BIKI *Vehicle: Wheeled Simulation*.

---

## 1. Architecture

```
SCR_CarControllerComponent ─► VehicleWheeledSimulation ─► RigidBody (Mass, CenterOfMass) + ground raycasts
   (input: steer/throttle/brake)         │
                                Engine → Clutch → Gearbox → Differentials → Axles → Suspension → Wheels
```

- Simulation family: `VehicleBaseSimulation → { VehicleWheeledSimulation, VehicleWheeledSimulation_SA_B,`
  `Tracked, Helicopter, FixedWing }`. `_SA_B` = an alternate (semi-arcade) wheeled variant.
- API (`VehicleWheeledSimulation`, 81 methods of its own plus 13 inherited): `SetSteering/GetSteering`, `SetThrottle/GetThrottle`,
  `SetBreak(in, hb)/GetBrake`, `SetClutch/GetClutch`, `GetGear`, `ForceEnableSimulation()` (cinematics
  only). Contrast tracked, which uses `SetInputs(steer, throttle)`. New in 1.9: `UpdateEngineConfiguration` and its
  siblings (clutch, differential, wheel, suspension, tyre) change float values of the simulation at run time. The
  change is not replicated.

## 2. Config-file composition model (key architectural fact)

The simulation is **assembled from reusable config files**, not inlined — so many vehicles share a
powertrain. A real vehicle references them and overrides a few values. From `UAZ469_base.et`:

| Part | Config file | Example |
|---|---|---|
| Engine | `Prefabs/Vehicles/Core/Configs/Engines/*.conf` | `Engine_UMZ452MI.conf` |
| Transmission | `…/Core/Configs/Transmissions/*.conf` | `Transmission_UAZ_4Speed.conf` (`Reverse 5.224`) |
| Suspension | per-vehicle `…/Configs/VehicleSimulationSuspension_*.conf` | UAZ suspension |
| Wheel (front/rear) | `…/VehicleSimulationWheelFront/Rear_*.conf` | UAZ wheels |
| Differential | `…/VehicleSimulationWheelDiff_*.conf` | UAZ diffs |
| Hit zones | `…/Core/Configs/HitZones/*.conf` | `Gearbox_Offroad.conf`, `Wheel.conf` |

## 3. Full config surface with real values (UAZ-469)

### Engine (`Engine_UMZ452MI.conf`)
`MaxPower 55` (kW) · `MaxTorque 172` (Nm) · `RpmMaxPower 3700` · `RpmMaxTorque 2100` ·
`Steepness 7` (torque-curve flattening) · `RpmIdle 800` · `RpmRedline 6000` · `RpmMax 6000`.
(Older versions of the file also set `Inertia 0.3` and `Friction 50`, and `Steepness` was 6.)

### Gearbox / differentials
`Transmission_UAZ_4Speed.conf` + `Reverse 5.224`. A **center differential** (`Diff_C`, `Type Locked`) plus per-axle
`Differential` configs (`Diff_01/02`). Differential types (BIKI): **Open** (equal torque, different
speeds) / **LSD** (limited slip). Ratio = "final drive".

### Axles → Suspension → Wheel (real UAZ)
Two axles. Front axle `MaxSteeringAngle 28` (rear = 0, non-steering). In 1.9 each axle also has a `Steering` object:
`Steering_Manual.conf` with `SteeringRatio 30` in front, `Steering_NonSteeringAxle.conf` at the rear.
- **Suspension** (`VehicleSimulationSuspension_UAZ469.conf`): `SpringRate 45` · `CompressionDamper 2925`
  · `RelaxationDamper 3800` · `MaxTravelUp 0.14` · `MaxTravelDown 0.12` (m).
- **Wheel** (`VehicleSimulationWheelFront_UAZ469.conf`): `Radius 0.4` · `Mass 38.6` (kg) ·
  `BrakeTorque 2200` (Nm).
- **Tyre / Pacejka** friction model (since 1.9 `TyreModel Pacejka2002` with `Pacejka2002_Car_80s.conf`; BIKI): longitudinal/lateral grip curves (Shape/Load/coefficients),
  `Thread` ratio for surface behavior; fill via context-menu on the sim instance then Apply-to-prefab.

### Body / physics
`RigidBody` with `Mass 1904` (kg) and `CenterOfMass 0 0.763 0.153` — CoM set realistically high for
weight transfer. `RaycastLayer "Vehicle"`. `Aerodynamics` (`ReferenceArea` + drag coeff). Inertia can be
manually overridden (`InertiaOverride`).

## 4. Bones / memory points (real names from UAZ-469)

| Purpose | PivotID(s) |
|---|---|
| Road wheels (sim `WheelPositions`) | `v_wheel_L01`, `v_wheel_R01`, `v_wheel_L02`, `v_wheel_R02` |
| Crew entry / idle | `driver_getIn`, `driver_idle`, `codriver_getIn/idle`, `passengerL_getIn/idle`, `passengerR_getIn/idle` |
| Body / doors | `v_body`, `v_door_L01_handle` … `v_door_R02_handle` |
| Effects / misc | `v_fx_exhaust`, `v_spare_tire_01`, `v_hood_jiggle` |

> 🐞 **Casing quirk:** the **simulation `WheelPositions`** use uppercase `v_wheel_L01/R01/L02/R02`, while
> the generic base template and some other components reference lowercase `v_wheel_l01/…`. Both appear in
> the same vehicle. Treat wheel-bone casing carefully and match your model's actual bone names (logged in
> [WIP_REGISTER](../../00_META/WIP_REGISTER.md)).

## 5. Colliders / FireGeo (real names)

FireGeo hit colliders are named `UCX_FG_<part>` / `UCS_FG_<part>`, e.g. from UAZ's gearbox hit zone:
`UCX_FG_Gearbox`, `UCS_FG_Driveshaft_01`, `UCS_FG_Driveshaft_02`, `UCX_FG_Differential_01`,
`UCX_FG_Differential_02`. General FBX collider prefixes: `UBX_`(box) `UCX_`(convex) `USP_`(sphere)
`UCL_`(cylinder) `UCS_`/`UTM_` · `OCC_`(occluder) · `_LODx`. Physics layer `"Vehicle"` (ground raycast).

## 6. Controller — `SCR_CarControllerComponent`

Input smoothing + engine/clutch/shifting behavior. BIKI documents its groups: gearbox type
(reverse/neutral/drive), steering-speed coefficient pairs `[km/h, °/s]` (forward/counter/center),
throttle `[rpm, throttle]` pairs (+ reverse + turbo reserve), brake curve, engine startup (failsafe
time, attempts, chance, air-intake drown), clutch (dis/engage time, couple RPMs), shifting (up/down RPM
+ min time + hill factors). UAZ uses a `ReverseCurve` among others.

## 7. Damage / sound / animation / network / AI

Same components as [14_Vehicles](README.md): `SCR_WheeledDamageManagerComponent` (Engine/Gearbox/Wheel/
Hull hit zones, off-road variants), `SCR_VehicleSoundComponent` (per-wheel points, signal-driven —
BIKI *Audio: Vehicle Damage*), `VehicleAnimationComponent` + `CarProcAnimComponent` (graph
`Vehicles_Wheeled_Graph.agr`, on the UAZ-469 `UAZ.agr`), `NwkMovementComponent` (replication, server-authoritative),
`AICarMovementComponent` (AI driving). HUD `VehicleHUD_wheeled.layout`.

## 8. Typical modding workflow

Inherit a vanilla base (BIKI tutorial: duplicate `UAZ469.et` → `UAZ469_modded.et`), swap the model +
materials, then tune the simulation by editing (or duplicating) the referenced engine/transmission/
suspension/wheel `.conf` files and the axle `WheelPositions`. See BIKI *Car Modding* / *Car Creation*
(Asset Preparation → Prefab Configuration → Simulation Configuration).

## 9. Relationship to tracked (completion reference)

Tracked reuses this stack but swaps: the sim (`VehicleTrackedSimulation`, `TripleDifferential`,
`V2Friction` instead of Pacejka), the controller (`SCR_TrackedControllerComponent`, `SetInputs`), and
network (`NwkTrackedMovementComponent`) — **but the vanilla tracked base lacks the Axles/Suspension/Wheel/
WheelPositions this page documents**. Use the UAZ structure above as the template to complete a tracked
vehicle's running gear (see [TrackedVehicles.md §4](TrackedVehicles.md)).

## 10. Vanilla wheeled vehicles

`Assets/Vehicles/Wheeled/`: BRDM2, BTR70, LAV25, M151A2, M923A1, M998, S105, S1203, T601, UAZ452, UAZ469,
Ural4320, V2101. BTR-70 (8×8) and LAV-25 (8×8) are the most complex wheeled setups.

## 11. Sources
- Extracted: `UAZ469_base.et`, `Engine_UMZ452MI.conf`, `VehicleSimulationSuspension_UAZ469.conf`,
  `VehicleSimulationWheelFront_UAZ469.conf`, `VehicleWheeledSimulation_Base.ct` (local reference only).
- BIKI *Vehicle: Wheeled Simulation*, *Car Modding*, *Car Creation*; public Script API
  `VehicleWheeledSimulation`. See [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
