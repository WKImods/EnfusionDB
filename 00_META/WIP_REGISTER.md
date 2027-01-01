# WIP / Incomplete Register

Central list of everything in vanilla Arma Reforger that is **work-in-progress, experimental, or
engine-supported-but-content-empty**, as discovered during documentation. Each item is marked ⚠ in its
own doc too. Verified from `catalog.db`, the scripts and the public Script API, game version 1.9.0.42.
Updated 2027-01-01.

## Legend
`⚠ WIP` scaffold present but unfinished · `⚧ EXPERIMENTAL` officially flagged experimental ·
`∅ EMPTY` engine class exists, no content · `🐞 QUIRK` documented oddity/limitation.

## Register

| Item | State | Evidence | Doc |
|---|---|---|---|
| **Tracked vehicles** | ⚠ WIP | 1 base prefab, 1 `.ct`, 1 persistence config; **0 children**; no model; the `.ct` has no running gear and no RPM values; reuses animation, HUD and damage of wheeled vehicles | [14_Vehicles/TrackedVehicles.md](../03_DATABASE/14_Vehicles/TrackedVehicles.md) |
| **Fixed-wing aircraft** | ⚧ EXPERIMENTAL / ∅ EMPTY | only the classes `VehicleFixedWingSimulation` and `AirplaneControllerComponent`; **0 prefabs**, no base, template or assets; comment in the script: *"Experimental code for testing"* | [14_Vehicles/FixedWingVehicles.md](../03_DATABASE/14_Vehicles/FixedWingVehicles.md) |
| **`ForceEnableSimulation()`** | 🐞 QUIRK | documented as "only meant for cinematics" on the wheeled and the tracked simulation | [TrackedVehicles.md §2](../03_DATABASE/14_Vehicles/TrackedVehicles.md) |
| **Wheel-bone PivotID casing** | 🐞 QUIRK | `WheelPositions` of the UAZ use `v_wheel_L01`, the base prefab and other components `v_wheel_l01`, in the same vehicle | [14_Vehicles/WheeledVehicles.md §4](../03_DATABASE/14_Vehicles/WheeledVehicles.md) |
| **No official turret-creation page** | 🐞 QUIRK/gap | turrets have no dedicated BIKI tutorial; documented only indirectly via weapon/vehicle pages (our doc fills it from extracted vanilla) | [15_Weapons/Turrets.md](../03_DATABASE/15_Weapons/Turrets.md) |

## Candidate areas to audit next (may reveal more WIP)
- Systems where an engine/script class exists but few/no prefabs use it (query `components_resolved`
  for `COUNT(DISTINCT prefab)=0..1` on notable component classes).
- Experimental-branch content (separate index; see the DB's Experimental tooling).

## How to add an entry
When a doc marks something ⚠/⚧/∅/🐞, add a row here with the evidence and a link. Keep the per-doc
marker and this register in sync.
