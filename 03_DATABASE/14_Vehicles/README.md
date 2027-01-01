# 14 — Vehicles

> Drivable/rideable entities: a `GenericEntity` prefab wired with a **compartment** system (seats),
> a **damage manager**, a **simulation** (wheeled/physics), lights, inventory and animation.
> Vanilla 1.9.0.42 ships 1,151 prefabs under `Prefabs/Vehicles`, parts included.

> **Deep-dive subpages:** [Wheeled Vehicle Simulation](WheeledVehicles.md) ✅ (engine/gearbox/axles/
> suspension/wheels, real UAZ values — the completion reference) · [Tracked Vehicle Systems](TrackedVehicles.md)
> ⚠WIP · [Fixed-Wing Vehicle Systems](FixedWingVehicles.md) ⚠WIP/experimental stub. Simulation family:
> `VehicleBaseSimulation → {Wheeled, Wheeled_SA_B, Tracked, Helicopter, FixedWing}`.
> Prefabs in 1.9.0.42: Wheeled **208**, Helicopter **30**, Tracked **1** (base only),
> Fixed-Wing **0**.

**Importance:** Very Important · **Modding complexity:** Advanced→Expert · **Learning difficulty:** High
**Performance impact:** high (physics, compartments, replication) · **Depends on:** [03 Prefabs](../03_Prefabs/),
[05 Components](../05_Components/), [12 Models](../12_Models/), [13 Animation](../13_Animation/).

---

## What it is
A **vehicle** is a prefab whose component set turns a model into something crew can enter, drive and
damage: compartments (driver/passenger/turret seats), a physics/wheeled simulation, a multi-part
damage model, lights, storage and animated parts (doors, wheels, suspension).

## Why it exists
- Compose a complex interactive machine from reusable systems rather than a monolithic vehicle class.
- Share crew/damage/inventory logic across cars, trucks, APCs and helicopters.

## How it works — the vehicle component signature (derived from vanilla)
Most common components in `Prefabs/Vehicles` (% of the 1,151 prefabs, parts and inherited components included), after
`MeshObject` (91%) and `RplComponent` (90%):
- **`SCR_DamageManagerComponent`** (69%) — hitzones, part destruction, health.
- **`ActionsManagerComponent`** (53%) — interactions (get in, open door…).
- **`SlotManagerComponent`** (36%) — attachment/part slots (wheels, doors, turrets).
- **`SCR_UniversalInventoryStorageComponent`** (29%) — trunk/cargo storage.
- **`SCR_BaseCompartmentManagerComponent`** (27%) — seats/compartments, enter/exit, roles.
- **`SCR_EditableVehicleComponent`** (20%) — editor placement/registration.
- Plus **`VehicleAnimationComponent`** (doors/wheels/suspension), **`BaseLightManagerComponent`**
  (head/brake/interior lights), faction affiliation, resource/fuel.

### Bases to inherit
`Prefabs/Vehicles/Core/` provides bases — e.g. `Wheeled_APC_Base.et`, `Helicopter_Base.et`, plus
light/glass bases (`VehicleLight_*_Base`, `DestructibleVehicleGlass_Base`). Concrete vehicles inherit
these ([03 Prefabs](../03_Prefabs/) inheritance model).

### Simulation
Wheeled vehicles use a physics **simulation** config (engine, gearbox, differentials, suspension,
wheels/tyres, steering). Helicopters use a rotor/air model. Tracked drivetrains reuse the wheeled/
compartment systems with a tracked simulation (fewer vanilla examples — partly inferred for mods).

### Compartments & crew
The compartment manager defines seats with **roles** (driver, gunner, cargo), entry points and the
camera/controls each gets. Turrets are their own `Turret` entities ([04 Entities](../04_Entities/))
slotted onto the hull.

### Damage
`SCR_DamageManagerComponent` splits the vehicle into hitzones/parts with health and destruction
states, feeding effects and mobility/functionality loss.

## Typical modding workflow
1. Prep the model with wheel/door/turret parts, colliders, FireGeo and animation bones ([12](../12_Models/)).
2. Inherit the closest `Vehicles/Core` base; set up the compartment manager (seats/roles) and slots.
3. Configure the simulation (engine/gearbox/suspension) and lights.
4. Set the damage manager hitzones; add inventory; wire `VehicleAnimationComponent` to door/wheel bones.
5. Place/spawn; ensure `RplComponent` for multiplayer.

## Engine limitations / notes
- Vehicles are **server-authoritative** and replication-heavy — get networking right early.
- Compartment/seat setup and simulation tuning are the hardest, error-prone parts.
- Tracked and naval/air sims are less represented in vanilla — expect inferred/manual work (the
  Prefab Builder flags this for tank/boat requests).
- Physics/collider quality drives both correctness and cost.

## Can it be safely modified? / Inheritance preferred?
**Inherit** a `Vehicles/Core` base; never fork vanilla vehicle prefabs. Reuse simulation/damage
configs where possible.

## Real vanilla example
`Prefabs/Vehicles/Core/Wheeled_APC_Base.et` (the Prefab Builder's pick for "APC"):
compartment manager + damage manager + slot manager + inventory + lights on a wheeled sim — the
template every wheeled armour inherits.

---
_Sources: `02_INDEX\catalog.db` (vehicle family component frequencies, `Vehicles/Core` bases)._
