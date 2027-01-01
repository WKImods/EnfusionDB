# Gameplay Framework — deep-dive

> The top-level orchestration that turns the core systems into a **playable match**: a `SCR_BaseGameMode`
> entity extended by mix-and-match **game-mode components**, with cross-cutting managers for **factions,
> spawning/respawn, scenarios, tasks**, and the **HUD**. This is where rules, scoring, and win conditions
> live.

**Importance:** Very Important · **Modding complexity:** Advanced · **Status:** ✅ complete
**Usage in 1.9.0.42 (prefabs that have it, inherited included):** `SCR_BaseHUDComponent` **708**, `SCR_FactionAffiliationComponent`
**438**, `SCR_PrefabSpawnable` **527**, `SCR_VehicleSpawnProtectionComponent` **240**. **Verified from:**
game-mode prefabs, class hierarchy, BIKI *General Game Mode Setup* / *Scenario Framework* / *Task System*.

---

## 1. Game mode = entity + pluggable components

- `SCR_BaseGameMode <- BaseGameMode` — the lowest usable game-mode **entity**; base prefab
  `Prefabs/MP/Modes/GameMode_Base.et`.
- `SCR_BaseGameModeComponent <- ScriptComponent` — **specialised components hook onto game events** and
  are **mixed and matched** (many work standalone). Examples: `SCR_NightModeGameModeComponent`,
  `SCR_TutorialGamemodeComponent`, `SCR_RadialMenuGameModeComponent`.
- Specialised modes inherit the base: `SCR_GameModeCampaign <- SCR_BaseGameMode` (Conflict).

**Vanilla modes** (`Prefabs/MP/Modes/`): `GameMode_Plain`, `GameMode_Deathmatch_*` (Automatic/Selection),
`GameMode_TeamDeathmatch_*`, `GameMode_CaptureAndHold_*` (+ Timer), `GameMode_Campaign`/`GameMode_CampaignHQC` (Conflict),
`GameMode_Editor`/`_Full` (Game Master). Build a custom mode by inheriting `GameMode_Base` and adding the
component combination you need (BIKI *General Game Mode Setup*).

## 2. Factions

- `FactionManager <- GenericEntity` / `SCR_FactionManager` — owns the factions (US, USSR, FIA, CIV) and
  their relations; configured via `Configs/Factions/*.conf`.
- `SCR_FactionAffiliationComponent` (438×) marks an entity's faction; character (374×) / vehicle (264×)
  variants. `SCR_ItemOutfitFactionComponent` / `SCR_OutfitFactionData` (157×) drive faction-specific
  clothing; `SCR_FactionBaseResourceComponent` (Conflict resources).

## 3. Spawning & respawn

- `SCR_RespawnSystemComponent` — respawn handling.
- Spawners: `SCR_PrefabSpawnable` (527×), `SCR_CatalogEntitySpawnerComponent` (75×, spawns from an entity
  catalog), `SCR_DefenderSpawnerComponent` (28×). Spawn points: `SCR_SpawnPointAreaMeshComponent`;
  `SCR_VehicleSpawnProtectionComponent` (240×) prevents spawn-camping vehicles.

> **Not game-mode spawning:** `SCR_DebrisSpawnable` (5,771×) and `SCR_ParticleSpawnable` (5,769×) are
> **destruction/effects** spawnable markers (debris/particles), unrelated to match spawning — kept
> distinct to avoid mislabeling.

## 4. Scenario Framework & tasks

- `SCR_ScenarioFrameworkSystem <- GameSystem` — build scenarios in the **World Editor** mostly by
  drag-and-drop (little/no scripting); set up via the **Game Mode Setup** plugin
  (`Configs/Workbench/GameModeSetup/ScenarioFramework.conf`) (BIKI *Scenario Framework (Setup Tutorial)*).
- **Task system** (`SCR_TaskSystem`) — objectives shown to players via base/extended task prefabs
  (`Prefabs/Tasks/BaseTask.et` / `ExtendedTask.et`), with ID/UI/state/ownership/visibility (BIKI *Task
  System Usage*).

## 5. Game Master (editor mode)

`GameMode_Editor` runs **Game Master** — a real-time curator mode (Arma 3 Zeus equivalent) that places
and controls editable entities live (`SCR_EditableEntityComponent` family; BIKI *Game Master*). Assets
appear in the editor via `SCR_PlaceableEntitiesRegistry` / editable-entity configs.

## 6. HUD

`SCR_BaseHUDComponent` (708×) hosts the on-screen info displays (`SCR_InfoDisplay`, gauges, damage,
weapon/vehicle info) — the same HUD system reused by vehicles, turrets and characters.

## 7. How it ties the game together

A match = a game-mode entity + components deciding rules/scoring/win conditions, using: factions
(who fights whom), spawning (how players enter), tasks/scenario (objectives), the core systems
(character/weapon/vehicle/damage), and networking (server-authoritative, see
[Replication](../20_Networking/Replication.md)).

## 8. Typical modding workflow

Use the **Game Mode Setup** plugin (or inherit `GameMode_Base`), pick a template
(Plain/Conflict/Scenario Framework), add faction managers + spawn points + tasks, and add/adjust
`SCR_BaseGameModeComponent`s for your rules. Register placeable assets for Game Master if needed.

## 9. Relationships & sources

- **Cross-refs:** [23_GameplayFramework](README.md), [16_Characters](../16_Characters/CharacterCore.md),
  [17_AI](../17_AI/AISystem.md), [18_Inventory](../18_Inventory/InventoryStorage.md) (arsenal),
  [20_Networking](../20_Networking/Replication.md), [19_UI](../19_UI/README.md) (HUD),
  [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
- **Sources:** game-mode prefabs (`Prefabs/MP/Modes/*`), class hierarchy; BIKI *General Game Mode Setup*,
  *Scenario Framework* (+ Setup Tutorial), *Task System Usage*, *Game Master* (local reference / official docs).
