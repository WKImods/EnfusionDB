# Networking & Replication — deep-dive

> How Enfusion keeps a multiplayer match consistent: a **server-authoritative** model where each
> networked entity carries an **`RplComponent`** (its network identity/node), replicated **properties**
> and **RPCs** synchronise state, and specialised **movement replication** components stream motion.
> `RplComponent` is part of **12,800 prefabs**. Only `MeshObject` and `RigidBody` are used more often.

**Importance:** Critical · **Modding complexity:** Expert · **Status:** ✅ complete
**Usage in 1.9.0.42 (prefabs that have it, inherited included):** `RplComponent` **12,800**, `NwkPhysicsMovementComponent` **274**,
`NwkMovementComponent` **241**, `NwkCarMovementComponent` **208**, `NwkHeliMovementComponent` **30**.
**Verified from:** `catalog.db` (`components_resolved`), public Script API `RplComponent`,
BIKI *Multiplayer Scripting*.

> Only 1,837 prefabs name `RplComponent` themselves, all others inherit it. Count with the table
> `components_resolved`, see [DB_GAP_ANALYSIS](../../00_META/DB_GAP_ANALYSIS.md).

---

## 1. Server-authoritative model

The **server decides**; clients render the result. E.g. damage is calculated on the server and the hit
is replicated to clients for effects (see [Damage](../24_Misc/DamageDestruction.md)). This is the
security foundation: **never trust the client**, validate every client→server call.

## 2. `RplComponent` — the network identity

`RplComponent <- BaseRplComponent` makes an entity (and its components) participate in replication; it
manages the entity's **RplNode** and, if `Recursive`, its children. Nearly every networked prefab has
one (12,800). Supporting pieces: `RplComponentClass`, `RplConnectionStats`, `RplComponentDebugDrawSystem`
(GameSystem, debug), and **replication-state-override** attributes `RplBeforeInjected` / `RplBeforeExtracted`
(control how a node behaves during spawn/insertion — inherit from parent or set to runtime).

## 3. Replicated properties & RPCs (script)

From BIKI *Multiplayer Scripting*:
- **`[RplProp]`** — mark a script variable as replicated; supports an **on-change callback** so clients
  react when the value updates.
- **RPCs** (`Rpc`/broadcast/ask patterns) — one machine triggers a method on others (server→clients,
  client→server-"ask"). RPCs must be **validated server-side** (authority, ownership, ranges).
- **Loadtime vs runtime replication** — some state replicates at spawn (loadtime), some continuously
  (runtime).

Official learning examples ship in the public API: `RplExample1ComponentColorAnim`,
`RplExample2ComponentColorAnim` (scripted demo components).

## 4. Movement replication (the `Nwk*` family)

Movement is high-frequency, so it has dedicated components (all `<- NwkMovementComponent <- GameComponent`):

| Component | Used by | For |
|---|---|---|
| `NwkPhysicsMovementComponent` | 274 | physics-driven objects |
| `NwkCarMovementComponent` | 208 | wheeled vehicles |
| `NwkVehicleMovementComponent` | — | generic vehicles |
| `NwkHeliMovementComponent` | 30 | helicopters |
| `NwkTrackedMovementComponent` | 1 | tracked (WIP) |
| `NwkSimpleMovementComponent` | — | simple movers |

Driven by two world systems: **`NwkMovementProducerSystem`** (authoritative side produces the state) and
**`NwkMovementConsumerSystem`** (remote side consumes/interpolates it).

## 5. What replicates across the game

Because `RplComponent` sits on 12,800 prefabs, replication underpins **every** networked system already
documented: character state/inventory, vehicle movement/damage, turret aiming, projectiles, destruction
phases, AI-driven entities. Each system replicates its own authoritative state; movement uses the `Nwk`
components; discrete events use RPCs; ongoing values use `[RplProp]`.

## 6. Modding rules

- Put an `RplComponent` on any entity that must exist for all players.
- Compute gameplay on the **server**; replicate results; validate all client input.
- Use `[RplProp]` for state, RPCs for events; pick the right `Nwk*Movement` for moving entities.
- Test with a second client and the replication debug draw.

## 7. Relationships & sources

- **Cross-refs:** [20_Networking](README.md), [24_Misc](../24_Misc/DamageDestruction.md) (server-side
  damage), [14_Vehicles](../14_Vehicles/TrackedVehicles.md) (`Nwk*Movement`), [16_Characters](../16_Characters/CharacterCore.md),
  [23_GameplayFramework](../23_GameplayFramework/README.md),
  [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
- **Sources:** BIKI *Multiplayer Scripting*, public Script API *RplComponent*
  (`…/ArmaReforgerScriptAPIPublic/interfaceRplComponent.html`) and Replication pages; `components_resolved`.
