# Fixed-Wing Vehicle Systems — ⚠ WIP / experimental stub

> Fixed-wing (aeroplane) support in Arma Reforger / Enfusion. **Status: engine stub only — even more
> incomplete than [tracked](TrackedVehicles.md).** There is a flight-simulation class and a controller
> class, but **no base prefab, no component template, no assets, and zero prefabs use it.**

**Importance:** Rarely Used (currently) · **Modding complexity:** Expert · **Status:** ⚠ **WIP / experimental**
**Verified from:** the real generated script bytes (`VehicleFixedWingSimulation.c` / `…Class.c`),
`VehicleHelicopterSimulation_Base.ct`, `catalog.db` (`components_resolved`), public Script API.
_Last verified: 1.9.0.42._

## What exists (engine classes only)

| Class | Inherits | Notes |
|---|---|---|
| `VehicleFixedWingSimulation` | `VehicleBaseSimulation` | the whole flight class — **exactly 9 methods + 3 callbacks** (full list below) |
| `VehicleFixedWingSimulationClass` | `VehicleBaseSimulationClass` | **empty body `{}`** — no registration fields at all (verified) |
| `AirplaneControllerComponent` | `VehicleControllerComponent` | input → simulation controller |

**Exact declared surface (verified from `scripts/Game/generated/Vehicle/VehicleFixedWingSimulation.c`):**
```
class VehicleFixedWingSimulation: VehicleBaseSimulation
{
    //! Experimental code for testing              // <- CLASS-LEVEL marker, whole class
    proto external GenericEntity GetOwner();
    proto external void GetCommonState(out notnull CommonStateV1 state);
    proto external void ApplyForces(vector totalForce, vector totalTorque);   // the only force entry point
    proto external float GetElevator();  proto external float GetAilerons();
    proto external float GetRudder();    proto external float GetThrottle();
    proto external float GetFlaps();     proto external bool  EngineIsOn();
    // callbacks:
    event void OnPostInit(IEntity owner);
    event void OnSimulate(float dt);
    event void OnDebugDraw(IEntity owner, bool isPlayerVehicle, bool isEditorMode);
}
```
So it is **9 proto methods + 3 events** — not the larger count some indexes report (those include the 13
methods inherited from `VehicleBaseSimulation`). The five control-surface getters are **read-only** — you feed forces yourself.

**Explicit experimental marker (official, corrected):** `//! Experimental code for testing` sits at the
**top of the class body** (before `GetOwner`), so it marks the **entire `VehicleFixedWingSimulation`
class**, not one method — the strongest possible "not production-ready" signal from Bohemia. Its `*Class`
companion having an **empty body** confirms nothing is registered/configurable yet.

## What is missing (verified)

- ❌ **0 prefabs** declare `VehicleFixedWingSimulation` (`components_resolved`: direct=0, resolved=0).
- ❌ **No base prefab** (no `FixedWingVehicle_Base.et`; contrast tracked's `TrackedVehicle_Base.et`).
- ❌ **No component template** in `Prefabs/Vehicles/Core/Components/` (only Wheeled/Tracked/Helicopter
  `.ct` exist there).
- ❌ **No fixed-wing assets** (`Assets/Vehicles/` has only `Generic`, `Helicopters`, `Wheeled`).
- ❌ **No persistence config, no anim graph, no HUD** for fixed-wing.

> The "Aircraft" hits in the prefab index are **hangars, shelter doors, runway decals and signs** — not
> flyable aircraft.

## Flight model — a RAW FORCE API, not a config-driven model (key architectural finding)

This is the single most important thing to understand about vanilla fixed-wing, and it is what makes it
**fundamentally different from the helicopter** (the only *working* aircraft flight model in vanilla):

- **Helicopter = config-driven.** Its sim is fully data-composed. Real
  `VehicleHelicopterSimulation_Base.ct` (verified):
  ```
  Simulation Helicopter {
   Engine HelicopterEngine { RPMMax 15000  RPMIdle 10000  StartUpTime 40  ShutdownTime 60 }
   Hull   HelicopterHull { }
   Rotors { HelicopterRotorMain {
     Force 10000 100000   RotorDiameter 10   TorqueForce 0 10000   AltNoForce 6000
     CyclicForwardSpeedCoef 0.2   CyclicAsideSpeedCoef 0.2   CollectiveSpeedCoef 0.5 } }
  }
  ```
  The engine ships `HelicopterEngine`, `HelicopterHull`, `HelicopterRotorMain` config classes → a modder
  fills values and the engine computes lift/torque.
- **Fixed-wing = no such config classes exist.** There is **no `AirplaneEngine`/`Wing`/`Aerofoil`/`Hull`
  config** and the `*Class` is empty. The class gives you **`ApplyForces(totalForce, totalTorque)`** and
  five *read-only* control-surface getters (`GetElevator/Ailerons/Rudder/Throttle/Flaps`). That means
  **all aerodynamics must be computed in EnforceScript** (lift, drag, control-surface authority, thrust)
  each `OnSimulate(dt)` and pushed in via `ApplyForces`. It is a bare physics hook, not a flight model.

**Consequence for a builder:** you are not "configuring" a plane the way you configure a helicopter — you
are **writing the entire flight physics** in script. That is why this is expert-level green-field work.

## To make it functional (much larger than tracked)

A modder would need to create **everything** from scratch, and — unlike the helicopter — the flight model
itself is **hand-written script physics**, not a config:
1. **Script the aerodynamics**: an `OnSimulate(dt)` that reads the five control-surface getters + airspeed,
   computes lift/drag/thrust/control torques, and calls `ApplyForces(totalForce, totalTorque)`.
2. A base prefab + a `VehicleFixedWingSimulation` component instance (no aero `.ct` template exists to
   inherit — you attach the component and drive it from your script).
3. An `AirplaneControllerComponent` setup mapping input → the sim.
4. An original aircraft model + skeleton (control-surface bones, gear, propeller/jet), colliders + FireGeo,
   a flight animation graph, HUD, sound, damage, and networking wiring.

Because even the scaffolding is absent **and** the physics is unconfigured, this is a **green-field,
expert** effort — treat as experimental. (The helicopter path is far more tractable: a real config-driven
model already exists to inherit and tune.)

## Relationships

- Simulation family sibling of [wheeled/tracked/helicopter](TrackedVehicles.md#2-architecture--class-families):
  `VehicleBaseSimulation → { Wheeled, Wheeled_SA_B, Tracked, Helicopter, FixedWing }`.
- Would depend on the same subsystems as other vehicles (compartments, damage, network, animation).

## Notes & sources

- **Cross-refs:** [14_Vehicles](README.md), [TrackedVehicles.md](TrackedVehicles.md),
  [DB_GAP_ANALYSIS](../../00_META/DB_GAP_ANALYSIS.md), [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
- **Sources:** public Script API `VehicleFixedWingSimulation` /
  `https://community.bistudio.com/wikidata/external-data/arma-reforger/ArmaReforgerScriptAPIPublic/interfaceVehicleFixedWingSimulation.html`;
  `catalog.db` `components_resolved` (0 usages).
