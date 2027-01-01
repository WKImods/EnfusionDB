# Enfusion Architecture — Overview (synthesis keystone)

> The recurring patterns that hold **all** Arma Reforger systems together, distilled from the 17 system
> deep-dives in this database. Read this first to understand *how the engine thinks*; then dive into any
> system. Every claim here is verified against extracted vanilla 1.9.0.42 + `components_resolved` (see each
> system doc and [DB_GAP_ANALYSIS](../00_META/DB_GAP_ANALYSIS.md)).

---

## 1. Entity–Component model

Everything in the world is a **`GenericEntity`** (141 direct subclasses: `ChimeraCharacter`, `Vehicle`,
`Turret`, `ParticleEffectEntity`, generators…) built from **components**. Each scripted component is a
**two-class pair**: `Foo : ScriptComponent` (logic) + `FooClass : ScriptComponentClass` (registration:
`DependsOn`/`Requires`/`CannotCombine`). Native components (`RigidBody`, simulations) don't end in
"Component".

## 2. Prefab inheritance + GUID references

Content is authored as **prefabs** (`.et`, 19,573): you **inherit** a base and override only what
differs (`Rifle : "{GUID}…/Rifle_Base.et" { … }`). Resources reference each other by **GUID + path**
(`"{16-hex}path"`) — no separate `.meta` files in the pack. Component templates (`.ct`) bundle reusable
component sets (e.g. `VehicleWheeledSimulation_Base.ct`).

## 3. Config composition (behavior vs data)

Tunable data lives in **reusable `.conf` files** referenced by prefabs — engines, transmissions,
suspensions, wheels, fire modes, hit zones, behavior-tree nodes. 160 classes derive from
`ScriptAndConfig`; this **separation of logic and data** is why one powertrain/hit-zone/fire-mode config
is shared by many prefabs.

## 4. The signal bus (audio ↔ animation ↔ HUD ↔ damage)

**Signals** are named gameplay values (`engineRPM`, `AimTurnTurret`, damage state, bone speed) published
by `SignalsManagerComponent` (**1,525×**). The **same signals** drive **audio** (engine pitch, damaged
layers), **animation** (`AnimationVariableMultiSignal`, proc-anim), and **HUD gauges** — keeping sound,
motion, and UI in sync from one source of truth.

## 5. Server-authoritative replication

The server decides; clients render. **`RplComponent` (on 12,800 of 19,573 prefabs)** is
each entity's network identity; state syncs via `[RplProp]` + RPCs; motion via the `Nwk*MovementComponent`
family (producer/consumer systems). Security follows: **never trust the client**.

## 6. Systems (the tick loop)

`GameSystem` (106) + `WorldSystem` (24) run per-frame/world logic complementing entities — one instance per
world: `BehaviorTreeSystem`, `ProcAnimSystem`, `VehicleSimulationSystem`, `NwkMovementProducerSystem`, `NwkMovementConsumerSystem`,
`ParticleEffectsSystem`, `SCR_ScenarioFrameworkSystem`.

## 7. Models, memory points, colliders (the model contract)

Models (`.xob`, 15,903) carry **LODs** (`_LODx`), a **FireGeo** (hit + inventory-action detection),
**colliders** (`UBX_`/`UCX_`/`USP_`/`UCL_`/`UCS_`/`UTM_`, `OCC_`), a **skeleton**, and **memory points**
(`PivotID`s) that gameplay binds to. Verified naming: wheels `v_wheel_L01/R01…`, weapon `barrel_muzzle`/
`barrel_chamber`/`eye`/`w_bolt`, weapon mount `v_gun_01`, character `lefthandprop`+`snap_weapon`, holster
`RightShoulderBlade`/`LeftShoulderBlade`, FireGeo colliders `UCX_FG_<part>`. Collision layer presets
**`Weapon`** (physics) + **`FireGeo`** (projectiles/actions).

## 8. The visual pipeline

**Model `.xob` → Material `.emat` (shader class + params, multi-layer weathering) → Texture `.edds`
(channel-packed BCR=BaseColor+Rough, NMO=Normal+Metal+Occlusion) → Surface `.gamemat`
(`SurfaceProperties`: friction/footstep-sound/decals).** Runtime overrides via
`ParametricMaterialInstanceComponent`.

## 9. Damage & destruction

A **damage manager** (`HitZoneContainerComponent`) holds **hit zones** (health pools + damage states);
damage arrives as data-oriented **damage effects** (bullet/blast/bleeding/…) via a `DamageEffectEvaluator`;
**`SCR_DestructionMultiPhaseComponent` (6,791×)** breaks objects through phases spawning
`SCR_DebrisSpawnable`/`SCR_ParticleSpawnable`. Damage-state **signals** feed audio/HUD.

## 10. Worlds & editing

Worlds (`.ent`, EBIN, 103) are **layers of placed entities**, filled by **generators** (forest/lake/road/
prefab + terrain-shaper), streamed on high-res **terrain** (`.ntile` 93,337 tiles). Content marked
`SCR_EditableEntityComponent` (1,930×) is manipulable in **Game Master**; **compositions**
(`SCR_SlotCompositionComponent` 1,500×) are reusable slotted groups.

## 11. Scale (vanilla file counts, 1.9.0.42)

| Type | Count | | Type | Count |
|---|---|---|---|---|
| `.ntile` terrain | 93,337 | | `.edds` texture | 29,137 |
| `.wav` audio | 19,512 | | `.et` prefab | 19,573 |
| `.xob` model | 15,903 | | `.anm` anim clip | 12,869 |
| `.emat` material | 10,402 | | `.c` script | 6,674 |
| `.ttile` terrain tex | 5,282 | | `.conf` config | 2,654 |
| `.layout` UI | 1,253 | | `.acp` audio proj | 707 |
| `.ptc` particle | 440 | | `.asi`/`.agr` anim | 237/127 |
| `.imageset` | 138 | | `.ent` world | 103 |

## 12. Most-used components (verified `components_resolved`)

Prefabs of 1.9.0.42 that have the component, inherited included.

| Component | Prefabs | System |
|---|---|---|
| `MeshObject` | 16,144 | model |
| `RigidBody` | 15,305 | physics |
| `RplComponent` | 12,800 | networking (identity) |
| `Hierarchy` | 8,662 | parent/child entities |
| `SCR_DestructionMultiPhaseComponent` | 6,791 | destruction |
| `Persistence` | 5,373 | save state |
| `ActionsManagerComponent` | 4,205 | user actions |
| `SCR_PreviewEntityComponent` | 2,275 | editor preview |
| `SCR_EditableEntityComponent` | 1,930 | editor / Game Master |
| `NavmeshCustomLinkComponent` | 1,674 | AI paths through doors, ladders |
| `SignalsManagerComponent` | 1,525 | signal bus (audio/anim) |
| `SCR_SlotCompositionComponent` | 1,500 | world compositions |

Further down: `SCR_UniversalInventoryStorageComponent` 836 (inventory), `SCR_BaseHUDComponent` 708 (HUD). The destruction
objects `SCR_DebrisSpawnable` and `SCR_ParticleSpawnable` are no components of their own, but sit in 5,771 and 5,769
prefabs.

## 13. The 17 system deep-dives

Vehicles: [Wheeled](14_Vehicles/WheeledVehicles.md) · [Tracked ⚠WIP](14_Vehicles/TrackedVehicles.md) ·
[Fixed-Wing ⚠WIP](14_Vehicles/FixedWingVehicles.md) — [Turrets](15_Weapons/Turrets.md) ·
[Weapon Core](15_Weapons/WeaponCore.md) · [Character](16_Characters/CharacterCore.md) ·
[Inventory](18_Inventory/InventoryStorage.md) · [Damage & Destruction](24_Misc/DamageDestruction.md) ·
[AI](17_AI/AISystem.md) · [Networking](20_Networking/Replication.md) ·
[Gameplay Framework](23_GameplayFramework/GameplayFramework.md) · [Animation](13_Animation/AnimationSystem.md) ·
[Audio](21_Audio/AudioSystem.md) · [Effects](22_Effects/EffectsParticles.md) ·
[Rendering](10_Materials/RenderingPipeline.md) · [Terrain](09_Terrain/TerrainSystem.md) ·
[UI](19_UI/UISystem.md) · [World Editor](08_WorldEditor/WorldEditorSystem.md) ·
[Scripting](06_Scripts/ScriptingSystem.md).

Also: [OFFICIAL_SOURCES](OFFICIAL_SOURCES.md) · [WIP register](../00_META/WIP_REGISTER.md) ·
[DB gaps](../00_META/DB_GAP_ANALYSIS.md).

## 14. The one-sentence model

**Enfusion = entities of two-class components, authored as inheriting prefabs, tuned by reusable configs,
coordinated through a shared signal bus and per-world systems, rendered from model→material→texture,
and kept consistent by server-authoritative replication.**
