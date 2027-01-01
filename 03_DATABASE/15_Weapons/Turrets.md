# Turret / Mounted-Weapon Systems — deep-dive

> How Arma Reforger mounts, aims, and operates **turrets** (vehicle and static mounted weapons): a
> turret is its **own entity** with an aiming component, a gunner compartment, a weapon slot, ammo
> storage, HUD, damage, camera and AI — attached to a vehicle (or placed standalone).

**Importance:** Important · **Modding complexity:** Advanced · **Status:** ✅ complete
**Usage in 1.9.0.42 (prefabs that have it, inherited included):** `SCR_TurretControllerComponent` **65**, `TurretComponent`
**60**, `AITurretAimingComponent` **65**, `WeaponSlotComponent` **65**. 65 prefabs have the entity class `Turret`.
**Verified from:** extracted `Turret_Base.et` + `LAV25_turret_base.et`, class hierarchy, public Script API.

---

## 1. A turret is an entity

`Turret <- GameEntity` (not just a component). Base prefab: **`Prefabs/Weapons/Core/Turret_Base.et`**
(helicopter variant: `HelicopterTurret_base.et`). It is attached to a vehicle via a **turret slot** or
placed standalone. Class family:

| Class | Inherits | Role |
|---|---|---|
| `Turret` | `GameEntity` | the turret entity |
| `TurretComponent` | `AimingComponent` | rotates the turret to aim (azimuth/elevation) |
| `TurretControllerComponent` / `SCR_TurretControllerComponent` | `CompartmentControllerComponent` | gunner input → aiming |
| `TurretCompartmentSlot` | `BaseCompartmentSlot` | the gunner seat |
| `AITurretAimingComponent` | — | AI aiming (PID-controlled) |
| `TurretSlotComponent` | `BaseAimingComponent` | turret attach slot on the vehicle |
| `SCR_TurretInventoryStorageManagerComponent` | `SCR_InventoryStorageManagerComponent` | ammo storage |

## 2. Component wiring (real, from `Turret_Base.et`)

`BaseWeaponManagerComponent` (DefaultWeaponIndex 0) · `SignalsManagerComponent` · `Persistence` ·
`ControllersManagerComponent` · `MeshObject` (the mount model) · `RigidBody { SimState Collision;`
`ModelGeometry 1; Static 1 }` (static collision) · `ProcAnimComponent` (drives turret rotation) ·
`SCR_BaseCompartmentManagerComponent` (a `TurretCompartmentSlot` → `TurretCompartment_Base.conf`;
`RestrictedItemTypes { "BINOCULARS" }`) · `SCR_BaseHUDComponent` (`SCR_WeaponInfoVehicle`,
`WeaponInfo.layout`, compartment "TurretCompartment") · `SCR_DamageManagerComponent` (destructible
`Turret` hit zone) · `SCR_TurretControllerComponent` (see §3) · `SCR_VehicleCameraDataComponent` ·
`WeaponSlotComponent` (see §4) · `ActionsManagerComponent` · `CompartmentAnimationComponent`.

## 3. Aiming (how the turret turns)

- `SCR_TurretControllerComponent` contains a nested **`AITurretAimingComponent`** with **PID
  controllers**: `AimingPID 5 8 0`, `AimingPIDMaxErrorIntegral 0.07`, `AimingBasePID 5 2 0`,
  `AimingBasePIDMaxErrorIntegral 0.3` (proportional/integral/derivative gains for smooth convergence
  onto the target angle). `TurretUnconsciousPosition 500 500`.
- Rotation is applied via `ProcAnimComponent` driven by **signals** — from the LAV-25 turret:
  **`AimTurnTurret`** (azimuth/yaw) and **`AimElevationTurret`** (elevation/pitch). These rotate the
  turret/gun bones.
- Azimuth/elevation are shown on the HUD via `SCR_VehicleTurretAzimuthDisplay` /
  `SCR_VehicleTurretElevationDisplay`.

## 4. Weapon mounting

`WeaponSlotComponent`:
- `useAimingType MainTurret`
- `AttachType InventoryStorageSlot { PivotID "v_gun_01"; Offset 0 2 -0.3; Angles 0 0 0 }` — the weapon
  attaches at bone **`v_gun_01`**.
- `WeaponTemplate "…/HeavyWeapons/HMG_M2HB_pintle.et"` — default weapon (the .50 cal HMG). Swap this for
  other mounted weapons; multi-weapon turrets use `SCR_MultiWeaponTurretDataHolder`.
- `SignalsSourceAccess { signalsSuffix "Turret" }` — namespaces the turret's signals.

## 5. Bones / memory points (real, from LAV-25 turret)

| Purpose | PivotID(s) |
|---|---|
| Weapon mount | `v_gun_01` |
| Gunner / commander crew | `gunner_getIn`, `gunner_idle`, `commander_getIn`, `commander_idle` |
| Hatches | `v_gunner_hatch`, `v_commander_hatch` |
| Sights / optics | `v_gunner_sight`, `v_commander_sight` |
| Seats / controls | `v_commander_seat`, `v_turret_joystick_L_handle` |
| AI / interior | `NPC_SnapPoint_01/02`, `int_DomeLight*` |

## 6. Colliders & layers

- Turret `RigidBody` uses **`ModelGeometry`** with `Static 1` (the mount is static collision).
- **Collision layer presets (from BIKI weapon/optic docs):** **`Weapon`** = physical interaction;
  **`FireGeo`** = projectile collisions **and** inventory-action detection. Mounted-weapon accessories
  typically carry both; if in-game actions don't appear, the layer preset is usually wrong.
- FBX collider prefixes as elsewhere (`UCX_`/`UBX_`/… , `_LODx`, FireGeo LOD).

## 7. Crew, damage, storage, AI, camera

- **Compartment:** `TurretCompartmentSlot` (gunner), get-in/switch-seat actions, restricts BINOCULARS.
- **Damage:** `SCR_DamageManagerComponent` with a destructible `Turret` hit zone (`VehiclePart_HZ.conf`).
- **Ammo:** `SCR_TurretInventoryStorageManagerComponent`; resupply via
  `SCR_ResupplyTurretBeltSupportStationAction`; open storage via `SCR_OpenTurretStorageAction`.
- **AI:** `AITurretAimingComponent` (+ `SCR_AIFindTurrets`, `SCR_AIDecoTestIsInTurret`,
  `SCR_AIDecoTargetWithinTurretAimingLimits`) lets AI man and aim turrets.
- **Camera:** `CharacterCamera1stPersonTurret` / `CharacterCamera3rdPersonTurret`.
- **Assembly:** `SCR_TurretAssemblyAction` (deployable/assembled weapons).

## 8. Real examples

- `Turret_Base.et` — pintle-mounted **HMG M2HB** on an M151A2 mount; the generic base.
- `LAV25_turret_base.et` — a full two-crew (gunner + commander) vehicle turret with sights, hatches,
  joystick animation, and `AimTurnTurret`/`AimElevationTurret` signals.
- Others: `TPKU_turret_base.et` (BTR periscope), helicopter turrets.

## 9. Typical modding workflow

Inherit `Turret_Base.et`; assign the turret model (with `v_gun_01` weapon bone + turret rotation bones +
crew/sight/hatch points); set the `WeaponTemplate`; tune the aiming PID + azimuth/elevation limits; wire
the `AimTurnTurret`/`AimElevationTurret` signals to the model's rotation bones via ProcAnim; add the
turret to a vehicle through its turret/compartment slot. There is **no dedicated official turret-creation
BIKI page** — turrets are documented indirectly via the weapon and vehicle tutorials (see sources).

## 10. Relationships & sources

- **Cross-refs:** [15_Weapons](README.md), [14_Vehicles](../14_Vehicles/README.md) (turrets mount on
  vehicles), [18_Inventory](../18_Inventory/README.md) (ammo storage), [17_AI](../17_AI/README.md),
  [19_UI](../19_UI/README.md) (HUD/displays), [13_Animation](../13_Animation/README.md) (ProcAnim),
  [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
- **Sources:** extracted `Turret_Base.et`, `LAV25_turret_base.et` (local reference); public Script API
  `Turret`/`TurretComponent`/`TurretControllerComponent`; BIKI *Weapon Creation* / *Weapon Optic
  Creation* (collider layer presets Weapon/FireGeo). No standalone turret page exists on BIKI (noted).
