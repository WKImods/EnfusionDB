# Progress Tracker

Legend: ✅ done · 🔄 in progress · ⬜ not started

## Game version 1.9.0.42 (January 2027)

The project continues as a repo of its own, see [Credits](../README.md#credits).

- ✅ **One command builds the database:** `update_db.py` finds the game, lets the official Workbench copy the files through
  its script API, builds and checks every index, and replaces the old database only if all of that worked. The old `.pak`
  reader and `pak_index.db` are gone, `file_index.db` takes their place.
- ✅ **Better index:** GUIDs come from the Workbench, so paths that are only written next to a GUID and are outdated no longer
  count. Inherited components are part of every answer of the app, the query API, the MCP server and the prefab builder.
- ✅ **Tests** with a tiny made-up game, run on every push.
- ✅ **Eight practice pages** on clothing, loadouts, inventory, testing and the changes in 1.9.
- ✅ **All docs checked against 1.9.0.42:** counts measured again, names that no longer exist removed or replaced, AI catalogs
  built again.
- ✅ The MCP tools for the AI catalogs read the ones of the own database. The search in them did not find its index before.
- ✅ **Checked against the rules of Bohemia Interactive:** no tool opens compiled game files any more. The preview pictures, the
  names of bones read from models, and the rig validator that needed them are gone. The MCP server no longer sends source text by
  default, and the docs have a non-commercial license. Details: [COMPLIANCE.md](LEGAL/COMPLIANCE.md). Entries further below
  describe the older state.
- ⬜ Experimental index not tested with 1.9.

| Index of 1.9.0.42 | Rows |
|---|---:|
| Files | 224,481 |
| Registered GUIDs | 99,729 |
| References | 208,749 |
| Prefabs | 19,573 |
| Script classes | 9,247 |

**Everything below is the log until August 2026.** Numbers, file names and tools in it are from that time.

## Foundation
- ✅ Install reconnaissance (game + tools located; D: has 411 GB free)
- ✅ Master file index — `02_INDEX\pak_index.db` — 222,536 files, 16 paks
- ✅ Full extraction — `01_RAW\extracted\` — 222,530 files, 32.3 GB, 0 failures
- ✅ Official ScriptAPI docs extracted — `01_RAW\tools_docs\ScriptAPI\`
- ✅ DB skeleton + META (plan / standard / progress)
- ✅ Semantic catalog built — `02_INDEX\catalog.db` via `04_TOOLS\build_catalog.py`
      (47,926 GUIDs · 206,153 dependency edges · 19,422 prefab-inheritance · 21,609
      component-usage edges · 9,004 script classes)
- ✅ **Importance + Complexity tags** — `02_INDEX\catalog.db.tags` via `04_TOOLS\build_tags.py`
      (28,974 objects; data-driven from usage/inheritance/reference counts)
- ✅ **Search app MVP** — `05_APP\server.py` + `index.html` (offline, EN/DE, global search,
      inheritance/dependency views, component browser, category tree, favorites/notes/recent,
      **importance badges + importance filter**)

## Systems (documentation)
1. ✅ Project Structure
2. ✅ Resource System
3. ✅ Prefabs
4. ✅ Entities
5. ✅ Components
6. ✅ Scripts
7. ✅ Configs
8. ✅ World Editor
9. ✅ Terrain
10. ✅ Materials
11. ✅ Textures
12. ✅ Models
13. ✅ Animation
14. ✅ Vehicles
15. ✅ Weapons
16. ✅ Characters
17. ✅ AI
18. ✅ Inventory
19. ✅ UI
20. ✅ Networking
21. ✅ Audio
22. ✅ Effects
23. ✅ Gameplay Framework
24. ✅ Remaining systems

**ALL 24 SYSTEM DOCS COMPLETE.** 🎉

## Post-Codex coordination (contracts in `00_META\contracts\`)
- Codex delivered: `AUDIT_REPORT.md` (data purity PASS; tool-provenance FAIL → pak tools to be
  quarantined by Codex), `INDEX_SCHEMA.md`, `QUERY_API_CONTRACT.md`, `UI_EXTENSION_CONTRACT.md`.
- ✅ **Query API v1 implemented** — `04_TOOLS\query_api.py` (all 10 ops, envelope + source tags +
  error model + `(name,file)` class-ambiguity handling), wired at server `/api/v1/<op>`. Tested vs
  contract anchors (SVD chain, Rifle_Base closure, revolver→Handgun plan). Legacy `/api/*` kept.
- ✅ **Dependency Resolver** (module, UI Extension Contract): `/api/v1/dependencies`, shared SVG
  graph slot, direction/transitive/depth, grouped-by-type, JSON export.
- ✅ **Inheritance Explorer** (module): `/api/v1/inheritance` ancestry+descendants, graph, export.
- ✅ **Component Wizard** (module): `/api/v1/component_usage` + new `component_cooccurrence` op
  (recommended siblings from real Vanilla usage), selectable set + prefab-skeleton + JSON export.
- ✅ **Script Builder** (module): scaffolds ScriptComponent (two-class) / `modded` override /
  `[BaseContainerProps]` config from documented Vanilla patterns; base-class validated via
  `get_object`; copy + `.c` export; clearly labelled "Inferred scaffold".
- ✅ **EXE re-packaged** with `query_api` + all 4 modules bundled (tested: `/api/v1` served from
  the frozen exe, 4 tool routes, legacy intact).
- Modules registered via manifests, in sidebar **Tools** + contextual right-panel actions; contract
  APIs only; work in all 3 themes; state preserved on theme/lang change.
- **My handshake list COMPLETE:** Prefab Builder (contract-adapted) · Dependency Resolver ·
  Inheritance Explorer · Component Wizard · Script Builder · Offline EXE.
  (Codex owns: pak-tool provenance quarantine + Prefab preview/thumbnails.)

## AI-integration concepts (split with Codex: Claude=1,2 · Codex=3,4)
- ✅ **MCP Server** (concept 1) — `04_TOOLS\mcp_server.py` (official `mcp` SDK, `MCPServer`, stdio):
  14 read-only `enfusion_*` tools wrapping Query API v1 + Context Pack + the 24 docs. Tested over
  stdio (initialize + tools/list=14 + tools/call). Config for Claude Code/Codex/Desktop +
  `mcp_evals.xml` (10 verified Q/A) in `04_TOOLS\MCP_README.md`.
- ✅ **Context-Pack Generator** (concept 2) — `04_TOOLS\context_pack.py`: task → one-shot Markdown
  bundle (closest base + component signature + resource placeholders + vanilla/inferred/manual +
  condensed system-doc context + code patterns + next steps). CLI + `enfusion_context_pack` tool.
  Consumes `prefab_builder` live → auto-reflects Codex's evidence-gating.
- ⬜ Codex owns: Config Builder (3) + Workbench Plugin Maker (4).

## Modular expansion — Vehicles/Tracked (Claude, 2026-08-03)
- ✅ **Official sources index** — `03_DATABASE\OFFICIAL_SOURCES.md` maps all 24 systems → real BIKI /
  public Script API URLs (previously **0** official links in any system doc).
- ✅ **Tracked Vehicle Systems — EXHAUSTIVE deep-dive** — `03_DATABASE\14_Vehicles\TrackedVehicles.md`
  fully rewritten, multi-source verified (extracted `TrackedVehicle_Base.et` + `VehicleTracked
  Simulation_Base.ct` + `VehicleWheeledSimulation_Base.ct` + `Tracked.conf`; Script API; full BIKI
  *Vehicle: Wheeled Simulation*). Covers: WIP-status evidence (only 3 files touch tracked; 0 children;
  no `Assets/Vehicles/Tracked`; sim `.ct` missing Axles/Wheel/Suspension/RPM), the tracked physics model
  (`TripleDifferential` + V2Friction `NonTread` + steer-factor splines), controller real values,
  bone/memory-point naming (`v_wheel_lNN/rNN` PivotIDs), colliders (`UBX_/UCX_/USP_/UCL_/UCS_/UTM_`,
  `OCC_`, `_LODx`) + physics layers (`VehicleCast`/`BasicVehicleObstacles`), animation (reuses wheeled
  graph), sound/damage/network/AI, full import workflow & rules, and a **missing/WIP checklist**.
  Cross-linked from `14_Vehicles`.
- Confirmed operational: `enfusion-mcp` `wiki_search`/`wiki_read` (BIKI) + `api_search` (public Script
  API) return real citable data — primary official-source pipeline for further expansion.
- ✅ **DB gap analysis** — `00_META\DB_GAP_ANALYSIS.md`: (A) index limitation — component-usage misses
  non-`*Component`/inherited/nested components (so sim/`RigidBody` usage under-reported; "0 prefabs"
  for sims is an index artifact, fix = broaden `build_catalog` matcher + resolve inheritance);
  (B) content WIP — **Tracked** (documented) + **Fixed-wing** (engine class, no plane content) are
  engine-ready but empty; next targets listed.
- ✅ **Separate HIGH-PRIORITY project** for tracked vehicles (README/ROADMAP/SPECS/PROGRESS +
  original config template) — goal: take tracked from WIP → functional. Not part of this repo.
- ✅ **Index gap fixed (additive)** — `04_TOOLS\build_components_full.py` → `components_all` (55,771) +
  `components_resolved` (199,435). Verified: `VehicleWheeledSimulation` 0→185, `RigidBody` 0→14,619,
  Helicopter 30, Tracked 1, Fixed-Wing 0. Legacy `components` + app/Query API untouched.
- ✅ **Fixed-Wing deep-dive** — `03_DATABASE\14_Vehicles\FixedWingVehicles.md` (⚠ WIP/experimental stub:
  engine classes only, `GetOwner()` = "Experimental code for testing", 0 prefabs/base/template/assets).
- ✅ **WIP register** — `00_META\WIP_REGISTER.md` (central ⚠/⚧/∅/🐞 list) + updated `DB_GAP_ANALYSIS.md`.
  Confirmed 1×-usage managers are by-design singletons, not WIP; only tracked/fixed-wing are sim anomalies.
- ✅ **Wheeled Vehicle Simulation deep-dive** — `03_DATABASE\14_Vehicles\WheeledVehicles.md` (✅ complete,
  185 prefabs): config-file composition model, full config surface with **real UAZ-469 values** (engine
  55kW/172Nm, suspension, wheel, mass/CoM), real bone/memory-point names (`v_wheel_L01/…`, crew/door/fx),
  FireGeo collider naming (`UCX_FG_*`), casing quirk. Serves as the tracked completion reference; real
  values fed into the Tracked project SPECS. **Vehicle simulation family now fully documented.**
- ✅ **Turret / mounted-weapon deep-dive** — `03_DATABASE\15_Weapons\Turrets.md` (✅, turret=entity,
  `TurretComponent` 58× / `SCR_TurretControllerComponent` 61×): PID aiming (`AimingPID 5 8 0`), signals
  `AimTurnTurret`/`AimElevationTurret`, weapon mount `WeaponSlotComponent`@`v_gun_01` (default HMG M2HB),
  gunner `TurretCompartmentSlot`, ammo storage + resupply, AI aiming, azimuth/elevation HUD, static
  `ModelGeometry` RigidBody, collider **layer presets Weapon/FireGeo**, real bones (v_gun_01, gunner/
  commander_*, v_*_sight/hatch, joystick). Real examples Turret_Base + LAV25. Cross-linked from 15_Weapons.
- ✅ **Weapon Core deep-dive** — `03_DATABASE\15_Weapons\WeaponCore.md` (✅, `WeaponComponent` 170×):
  muzzle pipeline (spawn `barrel_chamber` → exit `barrel_muzzle`, `ChamberedAmmo 1`, flash/case FX),
  fire modes as reusable configs (`MaxBurst` −1 auto/3 burst/single/safe), aim modifiers (Sway real
  values + stamina curve, Recoil, Zeroing), sights `eye`, attachments (`AttachmentMuzzle*` by caliber,
  underbarrel M203/GP25), magazine/ammo bases, collider layers Weapon/FireGeo. Cross-linked from 15_Weapons.
- ✅ **Character Core deep-dive** — `03_DATABASE\16_Characters\CharacterCore.md` (✅, `SCR_ChimeraCharacter`,
  ~40 components): real skeleton bones (`lefthandprop`+`snap_weapon`, holster `RightShoulderBlade`/
  `LeftShoulderBlade`, grenades `LeftArmVolume`, storage `Spine5`/`RightArm`, aim `Neck1`/`Head`/`stomach3`),
  weapon/grenade slots (`WeaponSlotType`/`Index`), inventory (`SCR_UniversalInventoryStorageComponent` 715×
  = most-used component in game), loadout/clothing (`BaseLoadoutManager`/`Cloth` + Uniform/Vest/Headgear/…
  bases), damage (`SCR_ExtendedDamageManagerComponent`), stamina (Run −0.008/Sprint −0.016 → feeds sway),
  identity/faction/rank/callsign, camera/command handlers, AI aiming/movement. Cross-linked from 16_Characters.
- ✅ **Inventory & Storage deep-dive** — `03_DATABASE\18_Inventory\InventoryStorage.md` (✅): item↔storage↔
  manager↔slot; **storage inherits `InventoryItemComponent` → storages are carriable items** (nesting);
  `SCR_ItemAttributeCollection` real (Weight 1.5, `m_Size SLOT_2x2`, `m_SlotType SLOT_BACKPACK`, preview);
  slot-type enum (`SLOT_ANY/BACKPACK/GADGETS_STORAGE/LOADOUT_STORAGE/WEAPONS_STORAGE`); storage types
  (Universal 715×=most-used component in game, Equipment 439×, Weapon 359×, Hand/medical/Identity 330-353×,
  Arsenal 174×, Vehicle 217×); manager 358×; actions Open/OpenVehicle/AttachItem. Noted
  `SCR_SlotCompositionComponent` 1478× = world-composition placement, NOT inventory. Cross-linked from 18_Inventory.
- ✅ **Damage & Destruction deep-dive** — `03_DATABASE\24_Misc\DamageDestruction.md` (✅): damage
  manager→hit zones→data-oriented DamageEffects (bullet/blast/bleeding/poison/fall/bandage, evaluator,
  server-authoritative) + multiphase destruction. Real character hit zones (Health 100, Blood 6000/1350s,
  Resilience 100/20s = shock buffer, ~16 body parts via reusable `.conf`, unconscious regen 0.4); vehicle
  (Hull 2000/Engine·Gearbox 300). `SCR_DestructionMultiPhaseComponent` **6469×** = 2nd-most-used component
  in game; `SCR_DestructibleBuildingComponent` 764×, Fractal 37×. State signals → sound/HUD. Cross-linked.
- ✅ **AI System deep-dive** — `03_DATABASE\17_AI\AISystem.md` (✅): world/agent/control/entity split;
  `ChimeraAIWorld` + `BehaviorTreeSystem`(WorldSystem); agent `SCR_ChimeraAIAgentFull` (BT +
  `AIFormationComponent` + `AIPathfindingComponent` + `AISmartActionUserComponent` + `SCR_AIConfigComponent`
  mapping goal-reactions→`.bt`); **113 behavior trees** (`.bt`, Behavior Editor, Chimera/Soldier+Group+Animals);
  goals Attack/Defend/Follow/Heal/GetIn/GetOut/MoveInFormation (120× each); perception 353×+knowledge 216×;
  movement char/car+pathfinding 479×; combat 353×; smart actions 434×; `SCR_AIVehicleUsageComponent` 233×.
  Cross-linked from 17_AI.
- ✅ **Networking & Replication deep-dive** — `03_DATABASE\20_Networking\Replication.md` (✅):
  server-authoritative; `RplComponent` = network identity, **11,337×** (most-used component in game;
  legacy table said 1,914 → fixed the 20_Networking README number too); `[RplProp]`+RPCs; movement
  replication `Nwk*MovementComponent` family (Physics 266×, Car 185×, Heli 29×, Tracked 1×) + producer/
  consumer world systems; replication-state override (`RplBeforeInjected/Extracted`); official
  `RplExample1/2ComponentColorAnim` demos. Cross-linked from 20_Networking.
- ✅ **Gameplay Framework deep-dive** — `03_DATABASE\23_GameplayFramework\GameplayFramework.md` (✅):
  `SCR_BaseGameMode` + mix-and-match `SCR_BaseGameModeComponent`; vanilla modes (Plain/Deathmatch/TeamDM/
  Capture&Hold/Conflict-Campaign/Editor-GameMaster); factions (`FactionManager` US/USSR/FIA/CIV,
  `SCR_FactionAffiliationComponent` 423×, outfit-faction 159×); respawn + spawners (PrefabSpawnable 473×,
  CatalogEntitySpawner, spawn protection 216×); Scenario Framework (drag-drop) + Task system; Game Master;
  HUD `SCR_BaseHUDComponent` 651×. Noted Debris/ParticleSpawnable (5749×/5392×) = destruction/effects, not
  game-mode spawning. Cross-linked from 23_GameplayFramework.
- ✅ **Animation System deep-dive** — `03_DATABASE\13_Animation\AnimationSystem.md` (✅): pipeline
  clip `.anm` (12,623) → graph `.agr` (135, state machine) → instance `.asi` (243), driven by animation
  variables/signals (449×); component families character (330×)/vehicle (273×)/weapon (150×)/item
  (compartment/flag/magazine/gadget); **procedural animation** (`ProcAnim` 118×→`CarProcAnim` 186×,
  `ProcAnimSystem`/`ProcAnimEditor` — track/wheel/suspension motion, the piece tracked WIP needs); rider
  **injection** (`AnimationAttachmentInfo` 107×, `BindingName "Vehicle"`); IK (`AnimationIKTargetInfo`).
  Cross-linked from 13_Animation.
- ✅ **Audio System deep-dive** — `03_DATABASE\21_Audio\AudioSystem.md` (✅): `.wav` (19,281) → `.acp`
  (708, sound events) → sound components → `SoundPointEventInfo` (408×) points, modulated by **signals**
  (`SignalsManagerComponent` **1448×** = shared bus with animation; sources hitzone-state 213×/bone-speed/
  gauge); component families (character/`SCR_CommunicationSound` 357×/vehicle 186×/weapon 177×/building 258×/
  projectile/radio/heli/static); damage-state audio + multiphase break/impact via material enums; Audio
  Editor authoring. Cross-linked from 21_Audio.
- ✅ **Effects & Particles deep-dive** — `03_DATABASE\22_Effects\EffectsParticles.md` (✅): `.ptc` (431)
  → `ParticleEffectEntity`(+Replicated) → `ParticleEffectsSystem`/`DistanceParticleEffectSystem`; effect
  components (`SCR_MuzzleEffect` 141×/`CaseEjecting` 115×/`Impact` 216×/exhaust 181×/`DustPerWheel` 186×/
  rocket-trace/explosion 149×); destruction FX `SCR_DebrisSpawnable` 5749×/`SCR_ParticleSpawnable` 5392×
  (tied to multiphase destruction 6469×); decals (`SpawnDecalEffect` 59×, tire tracks) + ambient; separate
  **gamepad haptic** family (Vehicle/Weapon/Gadget 216/166×, `GamepadTriggerEffect` 135×). Cross-linked.
- ✅ **Rendering Pipeline deep-dive** — `03_DATABASE\10_Materials\RenderingPipeline.md` (✅, spans
  Models/Materials/Textures, cross-linked from 10/11/12): Models `.xob` **15,835** (LODs/FireGeo/colliders/
  skeleton/memory points, FBX +Y) → Materials `.emat` **10,298** (shader-class root `MatPBRMulti`/`PBR2Layers`,
  multi-layer base+mud+dirt via masks + per-layer UV tiling, real `m260.emat` values; runtime
  `ParametricMaterialInstance` overrides) → Textures `.edds` **29,019** (channel-packed BCR=BaseColor+Rough,
  NMO=Normal+Metal+Occlusion, MCR/MASK/VFX, BC1–BC7) → Surfaces `.gamemat` (`GameMaterial<-SurfaceProperties`).
  Compliance note: models/textures are heavy protected assets → metadata/refs only, never redistributed.
- ✅ **Terrain System deep-dive** — `03_DATABASE\09_Terrain\TerrainSystem.md` (✅): `GenericTerrainEntity`;
  streamed tiles `.ntile` **93,337** (most numerous file type in the whole game) + `.ttile` 5,282; surfaces
  `.gamemat` (191) painted by masks → drive footstep/friction/decals; roads via `RoadNetworkBridgeComponent`
  36× + terrain-shaper line generators (`SCR_LineTerrainShaperGeneratorEntity` carves road/river into the
  heightfield); procedural forests (`ForestGenerator*`); World Editor terrain tools + snap-to-terrain;
  external QGIS/GDAL heightmap pipeline noted. Cross-linked from 09_Terrain.
- ✅ **UI System deep-dive** — `03_DATABASE\19_UI\UISystem.md` (✅): `.layout` (1,242) widget tree
  (Widget→UIWidget: containers/controls/`CanvasWidget`→Map/Graph/`ItemPreviewWidget` render-target);
  script menus (`MenuBase <- ScriptedWidgetEventHandler`, `ChimeraMenuBase`); **HUD** (`SCR_BaseHUDComponent`
  651× hosts `SCR_InfoDisplay` 215× in named slots via `SCR_InfoDisplaySlotHandler` 641×, each → a `.layout`;
  gauges bound to signals engineRPM/fuel); imagesets 139/styles 6/fonts 13; `#AR-` localization (String
  Editor). Cross-linked from 19_UI.
- ✅ **World Editor deep-dive** — `03_DATABASE\08_WorldEditor\WorldEditorSystem.md` (✅): worlds `.ent`
  (EBIN, 102) = layers of placed entities; procedural **generators** (`GeneratorBaseEntity` → forest/lake/
  road/prefab + `SCR_LineTerrainShaperGenerator` carving); **editable entities** `SCR_EditableEntityComponent`
  1923× (Game Master; char/vehicle/comment/group variants + filters/UI + `SCR_PlaceableEntitiesRegistry`);
  **compositions** `SCR_SlotCompositionComponent` 1478× (slotted reusable groups — world-building, not
  inventory); Conflict resource generators `SCR_ResourceGenerator` 564×; snap-to-terrain tools. Cross-linked.
- ✅ **Scripting (EnforceScript) deep-dive** — `03_DATABASE\06_Scripts\ScriptingSystem.md` (✅): 8,962
  classes/6,495 `.c`; C#-like OOP; most-subclassed roots (`ScriptComponent`/`Class` 171/169, `Managed` 179,
  `ScriptedWidgetComponent` 161, `AITaskScripted` 160, `ScriptAndConfig` 158, `GenericEntity` 141,
  `GameSystem` 96/`WorldSystem` 23); two-class component pattern; config-backed classes (config-composition
  backbone); attributes (`[Attribute]`/`[BaseContainerProps]`/`[ComponentEditorProps]`/`[RplProp]`);
  **`modded` only 3× in vanilla** (= mod extension mechanism); `sealed` 335×; modules/`.gproj`; Script API.
  Cross-linked from 06_Scripts.
- ✅ **Architecture Overview (synthesis keystone)** — `03_DATABASE\ARCHITECTURE_OVERVIEW.md`: distils the
  recurring cross-cutting patterns verified across all 17 system deep-dives (entity/two-class components;
  prefab inheritance + GUID refs; config composition; the **signal bus** audio↔anim↔HUD↔damage; server-
  authoritative replication; systems tick loop; model/memory-point/collider contract; visual pipeline
  model→material→texture→surface; damage/destruction; worlds/editing) + full **scale table** (file counts)
  + **most-used-components leaderboard** (RplComponent 11,337 … RigidBody 14,619) + links to all 17
  deep-dives. The "read this first" map of how the engine thinks.
- ✅ **Entity Hierarchy deep-dive** — `03_DATABASE\04_Entities\EntityHierarchy.md` (✅): verified chain
  `IEntity → GenericEntity (141 children) → BaseGameEntity → GameEntity → {Vehicle via BaseVehicle,
  ChimeraCharacter, Turret}`; GenericEntity = broad base (managers/cameras/decals/triggers/terrain/particle/
  generators/game-modes), GameEntity = the 3 simulated actors; entity/component/system distinction;
  **slots** `EntitySlotInfo <- PointInfo` (`InventoryStorageSlot`/`BaseCompartmentSlot`, `SlotManagerComponent`)
  = unifying attach mechanism at memory points; lifecycle. Cross-linked from 04_Entities.
- ✅ **Component System deep-dive** — `03_DATABASE\05_Components\ComponentSystem.md` (✅): base hierarchy
  `GenericComponent → GameComponent (58) / ScriptComponent (171) → ScriptGameComponent`; 1,171 component
  classes; two-class pattern; **slot components vs behavior components** (`BaseSlotComponent`/`WeaponSlot`/
  `WheelSlot`/`DoorSlot`/`AttachmentSlot`/`TurretSlot` place children at memory points via `SlotManagerComponent`);
  creation/compat rules `DependsOn`/`Requires`/`CannotCombine`; attach + nesting in prefab `components{}`.
  Cross-linked from 05_Components.
- ✅ **Prefab System deep-dive** — `03_DATABASE\03_Prefabs\PrefabSystem.md` (✅): **178 entity classes →
  19,422 prefabs** (composition over subclassing); **96.7% inherit** (18,774), 648 roots, 111 `.ct`;
  `.et` vs `.ct`; inheritance/override + final-instance override; nested prefabs; GUID refs (no `.meta`);
  prefab data; top bases = Destructible_Props/Building/Door/Glass (world is mostly props/buildings/
  destructibles → explains DestructionMultiPhase 6469×). Cross-linked from 03_Prefabs.
- ✅ **Foundation trio deep-dives** — `07_Configs\ConfigSystem.md` (`.conf` = serialised `BaseContainer` of
  `[BaseContainerProps]` root, 2,586 conf/116 roots, config composition + inheritance) · `02_ResourceSystem\
  ResourceSystemDeep.md` (GUID+path identity, `ResourceName` refs, inline GUID map no `.meta`, 47,926 GUIDs/
  206,153 edges/222,536 files, Resource Manager, dependency graph) · `01_ProjectStructure\ProjectStructureDeep.md`
  (16 paks→one tree, top dirs worlds 113k/Assets 40k/…, `.gproj`+modules, folder conventions, mod build/publish).
  All cross-linked. **→ Decomposition of the whole game into systems is now COMPLETE (all 24 systems have
  deep-dives or full coverage) + Architecture synthesis. Ready for the final verification.**
- ✅ **DECOMPOSITION COMPLETE + VERIFIED (2026-08-03).** Whole game decomposed system-by-system: **21
  deep-dive docs** (each system + foundation) + `ARCHITECTURE_OVERVIEW.md` (synthesis keystone), all
  cross-linked from the base READMEs. **Verification pass:** 467 internal links → **0 broken**; **19/19**
  spot-checked `components_resolved` numbers exact (RplComponent 11337, DestructionMultiPhase 6469,
  RigidBody 14619, EditableEntity 1923, SlotComposition 1478, SignalsManager 1448, UniversalInventory 715,
  HUD 651, WeaponComponent 170, Turret 58, CharacterController 353, WheeledSim 185, TrackedSim 1,
  FixedWingSim 0, …).
  Remaining open items are the honestly-flagged WIP areas (Tracked/Fixed-Wing content) in WIP_REGISTER,
  the legacy-`components`-table migration, and the high-priority Tracked Vehicle project.
- ✅ **Fixed-Wing deep-dive expanded + verified (2026-08-03).** Read the real generated bytes
  (`VehicleFixedWingSimulation.c` = **9 proto methods + 3 events**, `*Class` = **empty body**) and corrected the
  doc's earlier "23 methods" figure + moved the `//! Experimental code for testing` marker to class-level.
  Added the key architectural finding: fixed-wing is a **raw `ApplyForces(force,torque)` API with all
  aerodynamics hand-written in script**, contrasted against the real config-driven
  `VehicleHelicopterSimulation_Base.ct` (Engine/Hull/Rotors) — the only working vanilla flight model.

## Bohemia Interactive TOS / compliance (Claude, 2026-08-03)
- ✅ **Researched BI's actual terms** (Tools EULA, Game EULA, **Game Content Usage Rules**, EULA FAQ,
  Licenses/APL) and wrote **`00_META/LEGAL/BI_TERMS.md`** (sourced summary + ALLOWED/PROHIBITED + APL
  family) and **`COMPLIANCE.md`** (per-component mapping, enforced red lines, the honest
  extraction-method tension + official-Workbench path).
- ✅ Binding rules: **non-commercial only**; **no redistribution/hosting of extracted content**; **no
  reverse-engineering to access content** (intended reader = official Enfusion Workbench); original
  tools/output OK; reference vanilla by dependency not copy; no implied affiliation.
- ✅ **GitHub web version firmly REJECTED** (would host extracted vanilla content) — no longer "paused".
- ✅ **`00_META/source_policy.json`** created (was missing) → activates server's vanilla-only guard;
  encodes non_commercial / no_redistribution / no_public_hosting + disclaimer + sources.
- ✅ **`terms` Query API op** + **`enfusion_terms` MCP tool** (now **19** tools) = single source of
  truth consumed by the UI too.
- ✅ **UI Legal / Terms view** (⚖️, allowed/prohibited/sources/disclaimer) + persistent
  non-commercial/no-redistribution disclaimer strip in the sidebar; ScriptViewer/notice strings
  strengthened (non-commercial + Workbench-as-intended-reader).
- ✅ **`04_TOOLS/compliance_check.py`** — automated red-line self-check: **10/10 PASS** (policy scope,
  legal docs, terms op, content-free EXE + byte-scan for vanilla signatures, no bulk-export/upload,
  localhost-only bind, size-capped read_source). EXE rebuilt (6.56 MB) still content-free.

## GitHub packaging — content-free, push-ready repo (Claude, 2026-08-03)
- ✅ **Repo prepared for a (private) GitHub upload, TOS-compliant "tool not data" model.** Added root
  `README.md`, `SETUP.md` (build-from-your-own-game + MCP config), `LICENSE` (MIT for code), `.gitignore`,
  and `04_TOOLS/verify_repo_clean.py` (pre-push safety net). `git init` + initial commit `3fc7dee`.
- ✅ **Tracked set: 106 files, 0.93 MB — verified content-free.** Ships only original work: all 57 docs, all
  tools + MCP + build pipeline, the app. Excludes `01_RAW/` (32 GB rip), all of `02_INDEX/` (indices +
  **1,666 rendered vanilla thumbnails** + preview caches), generated projects, derived AI index, the `.exe`.
- 🐞 **Caught a real leak during verification:** the first `git add` tracked 1,775 files / 129 MB because
  `02_INDEX/thumbs/vanilla/*.png` (rendered previews of vanilla prefabs) slipped past the initial rules.
  Fixed: `.gitignore` now excludes all of `02_INDEX/` (keep `.gitkeep`) + image types + `**/thumbs/`, and
  `verify_repo_clean.py` now forbids image/thumbnail types. Re-verified → PASS.
- Note: docs contain minimal illustrative vanilla snippets (short quotations); disclosed in README/LICENSE.

## Backlog sweep — full producer/consumer sync + leftover cleanup (Claude, 2026-08-03)
- ✅ **MCP now exposes ALL 22 query_api ops → 27 `enfusion_*` tools (was 16 of 22 wrapped).** Added the 6
  previously-unexposed ops: `rig_search`, `rig_hierarchy`, `rig_validate`, `animation_graph`,
  `experimental_status`, `experimental_delta` (all read-only; verified working). No more consumer-behind-producer gap.
- ✅ **Reverted-German leftovers removed from the backend:** `op_docs` dropped the `has_de` field and `.de.md`
  handling; `op_read_doc` dropped the `lang`/`.de.md` logic — both are now clean English doc ops (app + MCP
  call them without `lang`, so no consumer breaks). Verified: docs=57 (no has_de), read_doc keys clean.
- ✅ **Stale doc claims fixed:** `DB_GAP_ANALYSIS` "made bilingual" → corrected to English-only (bilingual
  reverted); `02_PROGRESS` footer refreshed from the ancient "starting Phase 1" to the current state.
- ✅ Integrity self-check re-run → **ALL PASS**; EXE rebuilt with the cleaned `query_api`.

## MCP server sync (Claude, 2026-08-03)
- ✅ **`04_TOOLS/mcp_server.py` updated to expose the new backend ops → now 21 `enfusion_*` tools (was 19).**
  Added `enfusion_wip` (WIP/incomplete register) and `enfusion_docs` (lists ALL 57 doc files incl. deep-dive
  subpages). **Fixed a real gap:** `enfusion_read_doc` previously read only system READMEs — now it also
  accepts a repo path (e.g. `14_Vehicles/TrackedVehicles.md`, `ARCHITECTURE_OVERVIEW.md`) and returns any
  deep-dive/subpage via the backend `read_doc` op; the number/keyword topic mode stays backward-compatible.
  Verified by direct calls: wip=7 rows, docs=57, deep-dive read=19,788 chars, topic read + top-level read OK.
  **Note:** the MCP host must reconnect/restart the `enfusion-vanilla-db` server for the new tools to appear.

## Full integrity/completeness verification pass (Claude, 2026-08-03)
- ✅ **New reusable tool `04_TOOLS/db_integrity_check.py`** (companion to `compliance_check.py`) — one-shot
  health report over indices + docs. **Latest run: ALL PASS.**
- ✅ **Catalog integrity SOUND:** 222,536 files indexed; **0 dangling GUID references** (of 206,153);
  **18,774/18,774 (100%) `parent_guid` resolve**; 0 broken internal doc links (57 docs); 24/24 system
  READMEs; no stray/duplicate folders. All 22 query_api ops dispatch/validate correctly.
- ℹ️ **Two vanilla-data characteristics quantified (not errors, now documented in DB_GAP_ANALYSIS §A.4/5):**
  433 (2.3%) `parent_path` strings are stale-as-declared (GUID authoritative + always resolves); 2,803
  (5.8%) GUIDs reference resources not shipped as standalone files (base prefabs / clutter variants).
- ℹ️ index↔extracted-disk delta = **6** (case-insensitive Windows FS merges, per ProjectStructure doc) — benign.
- ✅ `compliance_check.py` re-run → still **10/10**.

## Completeness audit + Handbook doc-viewer + EN/DE (Claude, 2026-08-03)
- ✅ **Coverage audit:** all **222,536** extracted files indexed (pak_index) + retrievable via app/MCP;
  catalog 19,422 prefabs / 9,004 classes / 47,926 GUIDs / 206,153 refs. No extraction gap.
- ✅ **Placement fixes:** moved stray `04_Prefabs/BONE_MEMORY_SYSTEM.md` → `12_Models/BoneMemorySystem.md`
  (linked from its README); archived 34 foreign MasterKI process files under `17_AI/Memory/_archive/`
  (the 5 real `AI_*` catalogs stay). Reference tree now only holds reference material.
- ✅ **In-app Handbook doc-viewer (new "📖 Handbook/Handbuch" view)** — makes the 57 `03_DATABASE` docs
  browsable in the app (previously only via MCP/filesystem). Backend `query_api.py`: `op_docs` (list tree,
  skips `_archive`, flags `has_de`) + `op_read_doc` (read EN or the `.de.md` sibling, traversal-guarded,
  registered in OPS). Frontend: nav item, `renderDocs()`/`openDoc()`, a self-contained CSP-safe markdown
  renderer `mdToHtml()` (headings/tables/code/lists/blockquotes/links, internal `.md` links navigate in-app),
  follows the global EN/DE toggle with an "translation pending → showing English" fallback badge.
- ⏹ **Bilingual EN/DE — REVERTED per user (2026-08-03).** The user changed their mind mid-rollout; all
  German `.de.md` files were removed (33 deleted: the 3-doc pilot + partial agent output) and the 6 running
  translation agents were stopped. The doc-viewer's DE-specific UI (DE/EN badges, language-served badge,
  "translation pending" note, `lang` param on read_doc) was stripped → it is now a **clean English-only
  Handbook**. Backend `op_docs`/`op_read_doc` remain (harmless `has_de`/`lang` internals; no user-visible
  German). Verified: 0 `.de.md` remain, docs op lists 57 with DE=0, JS `node --check` OK.
- ✅ **EXE rebuilt to the current verified state (2026-08-03, 20:49, 6.89 MB).** Packaged binary tested
  live: page serves (📖 Handbook nav bundled), `docs` op = 57 (DE=0), `read_doc`/`wip` ops work;
  `compliance_check` on the new binary = **10/10** (still content-free). build_tmp cleaned up.

## WIP / Status view — extra UI feature (Claude, 2026-08-03)
- ✅ **New "🚧 WIP / Status" view in the app** (added as an extra, non-breaking — append-only, no existing
  module/positional-index touched). Backend: `query_api.py` `op_wip` reads `00_META/WIP_REGISTER.md` +
  `DB_GAP_ANALYSIS.md` (read-only, whitelisted) and returns them structured (legend, register table,
  engine-supported-but-empty table, index/DB limitations); registered in `OPS` as `wip`. Frontend:
  bilingual nav item under **Help**, `renderWip()` rendering native cards/tables, EN/DE + lang-toggle
  wired. Verified: `/api/v1/wip` HTTP 200 (register=7, content_wip=4, limitations=3, legend=4, UTF-8
  markers intact); JS `node --check` OK; page serves 200 with all wiring present.
- ✅ **EXE rebuilt (2026-08-03, 18:41, 6.88 MB)** with the WIP view + `op_wip` bundled. Verified: packaged
  EXE serves page HTTP 200 (WIP nav bundled) + `/api/v1/wip` HTTP 200 (register=7, legend=4); reads the
  real register docs from disk. `compliance_check.py` re-run on the new binary → **10/10 PASS** (still
  content-free: "bundles only index.html", "no embedded vanilla content signatures"). build_tmp cleaned up.

## ScriptViewer + Experimental + UX (Claude, 2026-08-03)
- ✅ **Vanilla ScriptViewer** (TOS-checked, local/personal-reference only, mirrors the official
  Workbench Script Editor; never bundled into the distributable; read-only, path-traversal-guarded,
  size-capped, copyright/provenance banner):
  - Query API op **`read_source`** (`query_api.py`) — read a `.c/.conf/.et/.emat/.layout` by `file`
    or `class`; wired at `/api/v1/read_source`.
  - MCP tool **`enfusion_read_source`** (now **18** tools) for the local AI.
  - UI: **Full Source** tab on prefab/class/component/text-file detail (line-number gutter +
    lightweight EnforceScript highlighting + copyright notice + copy), `.c`/`.conf` open in source
    view by default, and a dedicated **Code Viewer** tool (search any class/file → source).
- ✅ **Experimental tab** (🧪, clearly flagged, strictly separate from stable vanilla):
  - `build_experimental_index.py` — indexes a separately-configured **extracted** experimental tree
    (`ENFUSION_EXPERIMENTAL_ROOT`) into its own `02_INDEX\experimental_index.db` and diffs it vs the
    stable catalog (new/changed prefabs, classes, components). Stable DB never touched.
  - Query API ops **`experimental_status`** / **`experimental_delta`** (absent index → `available:false`).
  - UI: warning banner + delta view + honest onboarding when no experimental install is configured.
- ✅ **UX clarity pass**: new **Help & Guide** page (sections overview, provenance legend
  Vanilla/Inferred/Manual, ScriptViewer usage, tool list), clearer sidebar sections, copyright notices.
- ✅ EXE re-packaged (6.56 MB) — verified serving `/api/v1/read_source` + `/api/v1/experimental_status`.
- MODULES appended only (indices 8+: code-viewer, experimental); positional refs from Codex's modules
  left intact.

## Modules (dev tools)
- ✅ **Intelligent Prefab Builder & Assistant** — `04_TOOLS\prefab_builder.py` + app **🔧 Builder**
      tab + `/api/build`. Description → closest vanilla base, data-derived component signature,
      resource placeholders, confidence %, Vanilla/Inferred/Manual breakdown, compile-ready `.et`
      skeleton (inherits real base GUID). Handles beyond-vanilla concepts by nearest-family routing.
      Doc: `04_TOOLS\PREFAB_BUILDER.md`.
- ⬜ Planned: Dependency Resolver · Script Builder · Component Wizard · Inheritance Explorer

## Final
- 🔄 Standalone offline search app (`05_APP\`) — **running** (Python `server.py`). Now a full
      **concept 3-panel desktop UI**: sidebar (category nav + project + DB status), tabbed detail
      (Overview/Components/Scripts/Resources/Hierarchy/References/Notes) with Details, class
      hierarchy, script overview, grouped resources, breadcrumb + info strip; right panel
      (Quick Preview, Tags, Modding Info + usage rating, Language, Prefab Builder card, Notes).
      **UI changer**: Classic Dark / Dark Professional / Light Minimal themes. Search + importance
      filter + Prefab Builder + GUID lookup + Ctrl-K. Preview shows model ref (vanilla ships no
      rendered images; thumbnail cache `02_INDEX\thumbs\` + `/thumb` route ready).
      ✅ **Packaged to standalone `EnfusionDB.exe`** (6.5 MB, PyInstaller, no Python needed;
      DBs stay external in `02_INDEX`, `index.html`+`prefab_builder` bundled; `build_exe.cmd` rebuilds).
      Remaining: optional model-render thumbnailer, graph viz, full-text search.

---
_Last updated: 2026-08-03 — whole-game decomposition complete + verified; Handbook doc-viewer (English) +
WIP view added; MCP synced to all 22 backend ops (21 tools); full integrity audit ALL PASS; EXE current._
