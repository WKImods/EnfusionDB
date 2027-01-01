# 23 — Gameplay Framework (Game Modes)

> The top-level rules layer: a **`SCR_BaseGameMode`** world entity coordinating managers — factions,
> spawning, scoring, tasks — to turn a world of entities into a playable mode (Conflict, Capture &
> Hold, Game Master, campaign).

> **Deep-dive subpage:** [Gameplay Framework](GameplayFramework.md) ✅ — `SCR_BaseGameMode` +
> mix-and-match `SCR_BaseGameModeComponent`; vanilla modes (Plain/Deathmatch/TeamDM/Capture&Hold/Conflict/
> Editor); factions (`SCR_FactionAffiliationComponent` 438×), respawn/spawners, Scenario Framework, Task
> system, Game Master, HUD (`SCR_BaseHUDComponent` 708×).

**Importance:** Very Important · **Modding complexity:** Advanced→Expert · **Learning difficulty:** High
**Performance impact:** medium (managers, server) · **Depends on:** everything below it ·
**Lives in:** worlds (`.ent`), `Missions/`, `scripts/Game/…GameMode`.

---

## What it is
The gameplay framework is the **rules engine** of a match. A **`SCR_BaseGameMode`** entity sits at the
root of a [world](../08_WorldEditor/) and hosts **manager components** that implement the mode: who
the factions are, where/how players spawn, how score/tasks/win-conditions work.

## Why it exists
- Separate **rules** from **content**: the same prefabs/terrain host different modes by swapping the
  game-mode entity and its managers.
- Provide reusable services (factions, spawning, scoring, tasks) every mode composes.

## How it works

### `SCR_BaseGameMode` + managers
The game mode is an entity whose components are the systems of the match. From the real
`CAH_Arland1.ent`: `SCR_CaptureAndHoldManager`, `SCR_FactionManager`, `SCR_ScoringSystemComponent`
(with `EndGameAction`, `m_iScoreLimit`), `SCR_DebriefingScreenComponent`,
`SCR_NotificationSenderComponent`, spawn areas (`SCR_VehicleSpawn`, `SCR_SpawnPoint`,
`SCR_LoadoutManager`), and capture areas (`SCR_CaptureAndHoldArea`).

### Factions
`SCR_FactionManager` defines the sides (US/USSR/FIA…), their loadouts/arsenals, relationships and
colours — referenced by characters, vehicles and spawn logic.

### Spawning & loadouts
Spawn points/areas + a loadout manager decide where players enter and with what gear (loadout configs,
[07 Configs](../07_Configs/)). Vehicles spawn via `SCR_VehicleSpawn`.

### Scoring, tasks, win conditions
Scoring/objective components track progress (captures, kills) and trigger end-game when conditions
(score limit, timer) are met, feeding the debrief screen.

### Modes & missions
Vanilla modes live as worlds under `worlds/` (Conflict, Capture & Hold, Game Master, campaign) and are
exposed as **missions/scenarios** (`Missions/`, mission headers) the player selects. **Game Master**
is the live-editing mode built on the editable-entity system ([08 World Editor](../08_WorldEditor/)).

## Typical modding workflow
1. Create a world; add a `SCR_BaseGameMode` (or inherit a mode's base) as the root.
2. Add the manager components you need (factions, spawning, scoring, tasks) and configure them.
3. Place spawn points/areas, objectives; set loadouts via configs.
4. Expose it as a **mission/scenario** so it appears in the menu; test on a hosted server.
   (The MCP `scenario_create` / `scenario_create_conflict` helpers scaffold Conflict setups.)

## Engine limitations / notes
- Game modes are **server-authoritative** — managers run on the server; clients get replicated results.
- Composition matters: a mode is only as complete as its managers (missing spawn/faction manager = broken match).
- Reuse a vanilla mode base and retune rather than building the whole manager stack from scratch.
- Missions bind a world + mode + settings — keep those references consistent.

## Can it be safely modified? / Inheritance preferred?
**Inherit/compose** from vanilla mode bases and managers; extend via `modded`/new manager components.
Don't fork vanilla mode worlds — copy the pattern into your own.

## Real vanilla example
`worlds/CaptureAndHold/CAH_Arland1.ent` — a `SCR_BaseGameMode` wiring capture-and-hold, factions,
scoring, debrief, spawns and capture areas onto Arland: content + placement ([08 World Editor](../08_WorldEditor/))
+ rules (this system) = a playable match.

---
_Sources: `CAH_Arland1.ent` managers; `Missions/` + mode worlds; `02_INDEX\catalog.db`._
