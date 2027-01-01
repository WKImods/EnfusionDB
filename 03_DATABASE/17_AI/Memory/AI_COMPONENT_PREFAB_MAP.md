# Vanilla AI Component and Prefab Map

## Components

| Component | AI prefabs that declare it | Prefabs that inherit it |
|---|---:|---:|
| `NavmeshCustomLinkComponent` | 621 | 1065 |
| `TurretComponent` | 35 | 26 |
| `AICombatPropertiesComponent` | 31 | 96 |
| `ChimeraAIControlComponent` | 31 | 344 |
| `SCR_AISmartActionSentinelComponent` | 27 | 53 |
| `SCR_AICombatComponent` | 19 | 356 |
| `SCR_VehiclePerceivableComponent` | 17 | 223 |
| `SCR_AISmartActionComponent` | 15 | 424 |
| `AICarMovementComponent` | 14 | 195 |
| `RoadNetworkBridgeComponent` | 14 | 26 |
| `ChimeraAIVehicleControlComponent` | 12 | 196 |
| `AIPathfindingComponent` | 8 | 505 |
| `AIFormationComponent` | 7 | 129 |
| `ChimeraAIPathfindingComponent` | 6 | 234 |
| `PerceptionComponent` | 6 | 369 |
| `SCR_AIConfigComponent` | 5 | 128 |
| `NavmeshWorldComponent` | 4 | 0 |
| `SCR_AIVehicleUsageComponent` | 4 | 257 |
| `AICharacterAimingComponent` | 3 | 372 |
| `AICharacterHeadAimingComponent` | 3 | 372 |
| `AICharacterMovementComponent` | 3 | 372 |
| `AIChimeraBehaviorTreeComponent` | 3 | 134 |
| `SCR_AIGroupSettingsComponent` | 3 | 128 |
| `SCR_AIStaticArtilleryVehicleUsageComponent` | 3 | 0 |
| `SCR_MailboxComponent` | 3 | 130 |
| `AIControlComponent` | 2 | 0 |
| `AITurretAimingComponent` | 2 | 63 |
| `CharacterAimingComponent` | 2 | 373 |
| `CharacterHeadAimingComponent` | 2 | 373 |
| `SCR_AIUtilityComponent` | 2 | 0 |
| `SCR_CharacterPerceivableComponent` | 2 | 373 |
| `AIBehaviorTreeComponent` | 1 | 0 |
| `AIBirdManagerComponent` | 1 | 3 |
| `AIFlockMovementComponent` | 1 | 4 |
| `AIKnowledgeComponent` | 1 | 239 |
| `AISmartActionUserComponent` | 1 | 0 |
| `ChimeraCoverManagerComponent` | 1 | 3 |
| `SCR_AICharacterSettingsComponent` | 1 | 0 |
| `SCR_AIGroupCohesionComponent` | 1 | 0 |
| `SCR_AIGroupInfoComponent` | 1 | 130 |
| `SCR_AIGroupMovementComponent` | 1 | 130 |
| `SCR_AIGroupUtilityComponent` | 1 | 130 |
| `SCR_AIInfoComponent` | 1 | 0 |
| `SCR_AISettingsComponent` | 1 | 3 |
| `SCR_SpawnerAIGroupManagerComponent` | 1 | 16 |

## AI-relevant prefabs

| Prefab | Entity class | AI components | Selection evidence |
|---|---|---|---|
| `AI/AIAgents/ChimeraAIAgentFull.et` | `ChimeraAIAgent` | `AIBehaviorTreeComponent`, `AIFormationComponent`, `AIPathfindingComponent`, `SCR_AIConfigComponent`, `SCR_AIUtilityComponent`, `SCR_MailboxComponent` | AI path, AI entity class, AI component |
| `AI/AIAgents/ChimeraAIAgentVehicle.et` | `ChimeraAIAgent` | — | AI path, AI entity class |
| `AI/AIAgents/SCR_ChimeraAIAgentFull.et` | `SCR_ChimeraAIAgent` | `AIChimeraBehaviorTreeComponent`, `AIFormationComponent`, `AIPathfindingComponent`, `AISmartActionUserComponent`, `SCR_AICharacterSettingsComponent`, `SCR_AIConfigComponent`, `SCR_AIInfoComponent`, `SCR_AIUtilityComponent`, `SCR_MailboxComponent` | AI path, AI entity class, AI component |
| `PrefabLibrary/DefaultLibrary/Walls/Net/NetFence_02_Gate_01.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/AI/Groups/Group_Base.et` | `SCR_AIGroup` | `AIChimeraBehaviorTreeComponent`, `AIFormationComponent`, `AIPathfindingComponent`, `SCR_AIConfigComponent`, `SCR_AIGroupInfoComponent`, `SCR_AIGroupMovementComponent`, `SCR_AIGroupSettingsComponent`, `SCR_AIGroupUtilityComponent`, `SCR_MailboxComponent` | AI path, AI entity class, AI component |
| `Prefabs/AI/Groups/Slave_Group.et` | `SCR_AIGroup` | — | AI path, AI entity class |
| `Prefabs/AI/Navlinks/NavlinkJump.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI path, AI component |
| `Prefabs/AI/SCR_AIWorld.et` | `SCR_AIWorld` | `AIBirdManagerComponent`, `ChimeraCoverManagerComponent`, `NavmeshWorldComponent`, `SCR_AISettingsComponent` | AI path, AI entity class, AI component |
| `Prefabs/AI/SCR_AIWorld_Arland.et` | `SCR_AIWorld` | `NavmeshWorldComponent` | AI path, AI entity class, AI component |
| `Prefabs/AI/SCR_AIWorld_Cain.et` | `SCR_AIWorld` | `NavmeshWorldComponent` | AI path, AI entity class, AI component |
| `Prefabs/AI/SCR_AIWorld_Eden.et` | `SCR_AIWorld` | `NavmeshWorldComponent` | AI path, AI entity class, AI component |
| `Prefabs/AI/Waypoints/AIWaypoint_Animation.et` | `SCR_AIAnimationWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Animation_FastMove.et` | `SCR_AIAnimationWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Animation_SlowMove.et` | `SCR_AIAnimationWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_ArtillerySupport.et` | `SCR_AIWaypointArtillerySupport` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_AtEase.et` | `SCR_DefendWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Attack.et` | `SCR_EntityWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Base.et` | `SCR_AIWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_CaptureRelay.et` | `SCR_SmartActionWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Cycle.et` | `AIWaypointCycle` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Defend.et` | `SCR_DefendWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Defend_ConflictBaseTeamBackup.et` | `SCR_DefendWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Defend_ConflictBaseTeamPatrol.et` | `SCR_DefendWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Defend_CP.et` | `SCR_DefendWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Defend_Hierarchy.et` | `SCR_DefendWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Defend_Large.et` | `SCR_DefendWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Defend_Large_CO.et` | `SCR_DefendWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Defend_Small.et` | `SCR_DefendWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Defend_Small_CO_Interior.et` | `SCR_DefendWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_DefendSmall.et` | `SCR_DefendWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_DeploySmokeCover.et` | `SCR_DeploySmokeCoverWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Follow.et` | `SCR_EntityWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_ForcedMove.et` | `SCR_AIWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_GetIn.et` | `SCR_BoardingEntityWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_GetInNearest.et` | `SCR_BoardingTimedWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_GetInSelected.et` | `SCR_BoardingEntityWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_GetOut.et` | `SCR_BoardingWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_GetOutInstant.et` | `SCR_BoardingWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Heal.et` | `SCR_EntityWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_LoadSupplies.et` | `SCR_LoadSuppliesWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Loiter_CO.et` | `SCR_DefendWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Move.et` | `SCR_AIWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_ObservationPost.et` | `SCR_SmartActionWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_OpenGate.et` | `SCR_SmartActionWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Patrol.et` | `SCR_AIWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Patrol_Hierarchy.et` | `SCR_AIWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Scout.et` | `SCR_TimedWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_SearchAndDestroy.et` | `SCR_SearchAndDestroyWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Suppress.et` | `SCR_SuppressWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Suppress_Commanding.et` | `SCR_SuppressWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Suppress_Editor.et` | `SCR_SuppressWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_UnflipVehicle.et` | `SCR_EntityWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_UnflipVehicle_Editor.et` | `SCR_EntityWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_UnloadSupplies.et` | `SCR_UnloadSuppliesWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_UserAction.et` | `SCR_SmartActionWaypoint` | — | AI path, AI entity class |
| `Prefabs/AI/Waypoints/AIWaypoint_Wait.et` | `SCR_TimedWaypoint` | — | AI path, AI entity class |
| `Prefabs/Animals/Birds/BirdFlock_Base.et` | `SCR_Bird` | `AIChimeraBehaviorTreeComponent`, `AIFlockMovementComponent`, `AIPathfindingComponent` | AI entity class, AI component |
| `Prefabs/Animals/Birds/Columba_livia_domestica/BirdFlock_DomesticPigeon.et` | `SCR_Bird` | — | AI entity class |
| `Prefabs/Animals/Birds/Columba_livia_domestica/BirdFlock_PigeonBase.et` | `SCR_Bird` | — | AI entity class |
| `Prefabs/Animals/Birds/Columba_livia_domestica/BirdFlock_WoodPigeon.et` | `SCR_Bird` | — | AI entity class |
| `Prefabs/Animals/Birds/Larus_argentatus/BirdFlock_Seagull.et` | `SCR_Bird` | — | AI entity class |
| `Prefabs/Characters/Campaign/Final/BLUFOR/US_army/Campaign_US_AI.et` | `SCR_ChimeraCharacter` | `AIControlComponent`, `PerceptionComponent` | AI component |
| `Prefabs/Characters/Campaign/Final/OPFOR/USSR_Army/Campaign_USSR_AI.et` | `SCR_ChimeraCharacter` | `AIControlComponent`, `PerceptionComponent` | AI component |
| `Prefabs/Characters/Core/Character_Base.et` | `SCR_ChimeraCharacter` | `AICharacterAimingComponent`, `AICharacterHeadAimingComponent`, `AICharacterMovementComponent`, `AIPathfindingComponent`, `CharacterAimingComponent`, `CharacterHeadAimingComponent`, `ChimeraAIControlComponent`, `PerceptionComponent`, `SCR_AICombatComponent`, `SCR_CharacterPerceivableComponent` | AI component |
| `Prefabs/Characters/Factions/BLUFOR/US_Army/Guard/Character_US_AR_Guard.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent`, `SCR_AICombatComponent` | AI component |
| `Prefabs/Characters/Factions/BLUFOR/US_Army/Guard/Character_US_TL_Guard.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent`, `SCR_AICombatComponent` | AI component |
| `Prefabs/Characters/Factions/BLUFOR/US_Army/KS/KS_Bird.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent` | AI component |
| `Prefabs/Characters/Factions/BLUFOR/US_Army/KS/KS_Goblin.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent` | AI component |
| `Prefabs/Characters/Factions/BLUFOR/US_Army/KS/KS_GoblinNormal.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent` | AI component |
| `Prefabs/Characters/Factions/BLUFOR/US_Army/KS/KS_Phantom.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent` | AI component |
| `Prefabs/Characters/Factions/BLUFOR/US_Army/KS/KS_Sword.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent` | AI component |
| `Prefabs/Characters/Factions/BLUFOR/US_Army/KS/KS_TorturedDude.et` | `SCR_ChimeraCharacter` | `AICharacterAimingComponent`, `AICharacterHeadAimingComponent`, `AICharacterMovementComponent`, `AIPathfindingComponent`, `ChimeraAIControlComponent` | AI component |
| `Prefabs/Characters/Factions/BLUFOR/US_Army/KS/KS_Watkins.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent` | AI component |
| `Prefabs/Characters/Factions/BLUFOR/US_Army/KS/KS_WatkinsUnloaded.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent` | AI component |
| `Prefabs/Characters/Factions/INDFOR/FIA/Character_FIA_MG.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent`, `PerceptionComponent`, `SCR_AICombatComponent` | AI component |
| `Prefabs/Characters/Factions/INDFOR/FIA/Character_FIA_Sharpshooter.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent`, `SCR_AICombatComponent` | AI component |
| `Prefabs/Characters/Factions/INDFOR/FIA/Special Units/Character_FIA_Rebel_Sharpshooter.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent`, `PerceptionComponent`, `SCR_AICombatComponent` | AI component |
| `Prefabs/Characters/Factions/OPFOR/USSR_Army/Guard/Character_USSR_AR_Guard.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent`, `SCR_AICombatComponent` | AI component |
| `Prefabs/Characters/Factions/OPFOR/USSR_Army/Guard/Character_USSR_SL_Guard.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent`, `SCR_AICombatComponent` | AI component |
| `Prefabs/Characters/Tutorial/Character_Tutorial_NPCBase.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent` | AI component |
| `Prefabs/Characters/Tutorial/Instructor_Base.et` | `SCR_ChimeraCharacter` | `AICharacterAimingComponent`, `AICharacterHeadAimingComponent`, `AICharacterMovementComponent`, `AIPathfindingComponent`, `CharacterAimingComponent`, `CharacterHeadAimingComponent`, `ChimeraAIControlComponent`, `PerceptionComponent`, `SCR_AICombatComponent`, `SCR_CharacterPerceivableComponent` | AI component |
| `Prefabs/Characters/Tutorial/Narrative/Ambulance_Doctor.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent`, `SCR_AICombatComponent` | AI component |
| `Prefabs/Characters/Tutorial/Narrative/Mechanic.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent`, `SCR_AICombatComponent` | AI component |
| `Prefabs/Characters/Tutorial/Narrative/RadioCommander.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent`, `SCR_AICombatComponent` | AI component |
| `Prefabs/Characters/Tutorial/Narrative/Soldier_DoorGuard.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent`, `SCR_AICombatComponent` | AI component |
| `Prefabs/Characters/Tutorial/Narrative/Soldier_Friend.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent`, `SCR_AICombatComponent` | AI component |
| `Prefabs/Characters/Tutorial/Narrative/Soldier_Outside_01.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent`, `SCR_AICombatComponent` | AI component |
| `Prefabs/Characters/Tutorial/Narrative/Soldier_Outside_02.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent`, `SCR_AICombatComponent` | AI component |
| `Prefabs/Characters/Tutorial/Narrative/Soldier_Victim.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent`, `SCR_AICombatComponent` | AI component |
| `Prefabs/Characters/Tutorial/Narrative/WavingGuy.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent`, `SCR_AICombatComponent` | AI component |
| `Prefabs/Characters/Tutorial/Narrative/WC_Maggot.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent`, `SCR_AICombatComponent` | AI component |
| `Prefabs/Compositions/Misc/CombatOps/CP_Headquarters_S_USSR_01.et` | `GenericEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Compositions/Misc/SubCompositions/Furniture/Table_Desk_USSR_06_Logistics.et` | `GenericEntity` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Compositions/Misc/SubCompositions/Sandbag_MG_USSR_02_PKM.et` | `GenericEntity` | `TurretComponent` | AI component |
| `Prefabs/Compositions/Slotted/SlotFlatSmall/SupplyStorage_S_US_01.et` | `GenericEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Compositions/Slotted/SlotFlatSmall/SupplyStorage_S_USSR_01.et` | `GenericEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Compositions/Slotted/SlotRoadLarge/Checkpoint_L_US_01.et` | `GenericEntity` | `RoadNetworkBridgeComponent` | AI component |
| `Prefabs/Compositions/Slotted/SlotRoadLarge/Checkpoint_L_USSR_01.et` | `GenericEntity` | `RoadNetworkBridgeComponent` | AI component |
| `Prefabs/Compositions/Slotted/SlotRoadLarge/CheckpointUnderConstruction_L_US_01.et` | `GenericEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Compositions/Slotted/SlotRoadLarge/CheckpointUnderConstruction_L_US_02.et` | `GenericEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Compositions/Slotted/SlotRoadMedium/Checkpoint_M_US_01.et` | `GenericEntity` | `RoadNetworkBridgeComponent` | AI component |
| `Prefabs/Compositions/Slotted/SlotRoadMedium/Checkpoint_M_USSR_01.et` | `GenericEntity` | `RoadNetworkBridgeComponent` | AI component |
| `Prefabs/Compositions/Slotted/SlotRoadMedium/CheckpointUnderConstruction_M_US_01.et` | `GenericEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Compositions/Slotted/SlotRoadMedium/CheckpointUnderConstruction_M_US_02.et` | `GenericEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Compositions/Slotted/SlotRoadSmall/Checkpoint_S_US_01.et` | `GenericEntity` | `RoadNetworkBridgeComponent` | AI component |
| `Prefabs/Compositions/Slotted/SlotRoadSmall/Checkpoint_S_USSR_01.et` | `GenericEntity` | `RoadNetworkBridgeComponent` | AI component |
| `Prefabs/Compositions/Slotted/SlotRoadSmall/CheckpointUnderConstruction_S_US_01.et` | `GenericEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Compositions/Slotted/SlotRoadSmall/CheckpointUnderConstruction_S_US_02.et` | `GenericEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Groups/BLUFOR/AmbientPatrols/Group_US_FireTeam_NotSpawned.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/AmbientPatrols/Group_US_MachineGunTeam_NotSpawned.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/AmbientPatrols/Group_US_RifleSquad_NotSpawned.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/AmbientPatrols/Group_US_SentryTeam_NotSpawned.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/AmbientPatrols/Group_US_Team_LAT_NotSpawned.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/GreenBerets/Group_US_GreenBeret_SentryTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/GreenBerets/Group_US_GreenBeret_Squad.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/GreenBerets/Suppressed/Group_US_GreenBeret_ReconSquad.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/GreenBerets/Suppressed/Group_US_GreenBeret_ReconTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/Group_US_AmmoTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/Group_US_Base.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/Group_US_EngineerTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/Group_US_FireTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/Group_US_FireTeam_Guard.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/Group_US_LightFireTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/Group_US_MachineGunTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/Group_US_MedicalSection.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/Group_US_PlatoonHQ.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/Group_US_ReconTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/Group_US_RifleSquad.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/Group_US_SapperTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/Group_US_SentryTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/Group_US_SniperTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/Group_US_Team_GL.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/Group_US_Team_LAT.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/Group_US_Team_Suppress.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/Group_US_Transport.et` | `SCR_AIGroup` | `SCR_AIGroupSettingsComponent` | AI entity class, AI component |
| `Prefabs/Groups/BLUFOR/OmegaGroups/KS05_SF_GROUP_A.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/OmegaGroups/KS05_SF_GROUP_B.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/BLUFOR/OmegaGroups/KS05_SF_GROUP_C.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/Campaign/Group_FIA_Remnants.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/Campaign/Group_FIA_Remnants_AT.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/Campaign/Group_FIA_Remnants_Base.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/Campaign/Group_FIA_Remnants_Fireteam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/Campaign/Group_FIA_Remnants_MG.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/Campaign/Group_FIA_Remnants_Patrol.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/Campaign/Group_FIA_Remnants_Sniper.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/Campaign/Group_Remnants_Base.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/Campaign/Group_US.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/Campaign/Group_US_Defenders.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/Campaign/Group_USSR.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/Campaign/Group_USSR_Defenders.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/Campaign_PlayableGroup.et` | `SCR_AIGroup` | `SCR_AIGroupCohesionComponent` | AI entity class, AI component |
| `Prefabs/Groups/CaptureAndHold_PlayableGroup.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/AmbientPatrols/Group_FIA_FireTeam_NotSpawned.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/AmbientPatrols/Group_FIA_LoneWolfSniper_NotSpawned.et` | `SCR_AIGroup` | `SCR_AIConfigComponent` | AI entity class, AI component |
| `Prefabs/Groups/INDFOR/AmbientPatrols/Group_FIA_MachineGunTeam_Elite_NotSpawned.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/AmbientPatrols/Group_FIA_MachineGunTeam_NotSpawned.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/AmbientPatrols/Group_FIA_PartisanTeam_NotSpawned.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/AmbientPatrols/Group_FIA_ReconTeam_NotSpawned.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/AmbientPatrols/Group_FIA_RifleSquad_NotSpawned.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/AmbientPatrols/Group_FIA_SniperTeam_NotSpawned.et` | `SCR_AIGroup` | `SCR_AIConfigComponent` | AI entity class, AI component |
| `Prefabs/Groups/INDFOR/AmbientPatrols/Group_FIA_Team_AT_NotSpawned.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/Group_FIA_AmmoTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/Group_FIA_Base.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/Group_FIA_FireTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/Group_FIA_LightFireTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/Group_FIA_MachineGunTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/Group_FIA_MedicalSection.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/Group_FIA_PlatoonHQ.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/Group_FIA_ReconTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/Group_FIA_RifleSquad.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/Group_FIA_SapperTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/Group_FIA_SentryTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/Group_FIA_SharpshooterTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/Group_FIA_Team_AT.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/INDFOR/Group_FIA_Team_LAT.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/AmbientPatrols/Group_USSR_FireGroup_NotSpawned.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/AmbientPatrols/Group_USSR_MachineGunTeam_NotSpawned.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/AmbientPatrols/Group_USSR_RifleSquad_NotSpawned.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/AmbientPatrols/Group_USSR_SentryTeam_NotSpawned.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/AmbientPatrols/Group_USSR_Team_AT_NotSpawned.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Group_USSR_AmmoTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Group_USSR_Base.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Group_USSR_EngineerTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Group_USSR_FireGroup.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Group_USSR_FireGroup_Guard.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Group_USSR_LessArmored.et` | `SCR_AIGroup` | `AIFormationComponent` | AI entity class, AI component |
| `Prefabs/Groups/OPFOR/Group_USSR_LightFireTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Group_USSR_MachineGunTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Group_USSR_ManeuverGroup.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Group_USSR_MedicalSection.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Group_USSR_PlatoonHQ.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Group_USSR_RifleSquad.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Group_USSR_SapperTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Group_USSR_SearchGroup.et` | `SCR_AIGroup` | `AIFormationComponent` | AI entity class, AI component |
| `Prefabs/Groups/OPFOR/Group_USSR_SentryTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Group_USSR_Team_AT.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Group_USSR_Team_GL.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Group_USSR_Team_LAT.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Group_USSR_Team_Suppress.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Group_USSR_Transport.et` | `SCR_AIGroup` | `SCR_AIGroupSettingsComponent` | AI entity class, AI component |
| `Prefabs/Groups/OPFOR/Group_USSR_WithDriver.et` | `SCR_AIGroup` | `AIFormationComponent` | AI entity class, AI component |
| `Prefabs/Groups/OPFOR/KLMK/Group_USSR_AmmoTeam_KLMK.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/KLMK/Group_USSR_FireGroup_KLMK.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/KLMK/Group_USSR_LightFireTeam_KLMK.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/KLMK/Group_USSR_MachineGunTeam_KLMK.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/KLMK/Group_USSR_ManeuverGroup_KLMK.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/KLMK/Group_USSR_MedicalSection_KLMK.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/KLMK/Group_USSR_PlatoonHQ_KLMK.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/KLMK/Group_USSR_ReconTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/KLMK/Group_USSR_RifleSquad_KLMK.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/KLMK/Group_USSR_SapperTeam_KLMK.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/KLMK/Group_USSR_SentryTeam_KLMK.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/KLMK/Group_USSR_Team_AT_KLMK.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/KLMK/Group_USSR_Team_GL_KLMK.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/KLMK/Group_USSR_Team_LAT_KLMK.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/KLMK/Group_USSR_Team_Suppress_KLMK.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Naval_Infantry/Group_USSR_AmmoTeam_NI.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Naval_Infantry/Group_USSR_FireGroup_NI.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Naval_Infantry/Group_USSR_LightFireTeam_NI.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Naval_Infantry/Group_USSR_MachineGunTeam_NI.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Naval_Infantry/Group_USSR_ManeuverGroup_NI.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Naval_Infantry/Group_USSR_MedicalSection_NI.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Naval_Infantry/Group_USSR_PlatoonHQ_NI.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Naval_Infantry/Group_USSR_RifleSquad_NI.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Naval_Infantry/Group_USSR_SapperTeam_NI.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Naval_Infantry/Group_USSR_SentryTeam_NI.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Naval_Infantry/Group_USSR_Team_AT_NI.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Naval_Infantry/Group_USSR_Team_GL_NI.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Naval_Infantry/Group_USSR_Team_LAT_NI.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Naval_Infantry/Group_USSR_Team_Suppress_NI.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Spetsnaz/Group_USSR_Spetsnaz_SentryTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Spetsnaz/Group_USSR_Spetsnaz_Squad.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Spetsnaz/Suppressed/Group_USSR_Spetsnaz_ReconSquad.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/OPFOR/Spetsnaz/Suppressed/Group_USSR_Spetsnaz_ReconTeam.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Groups/PlayableGroup.et` | `SCR_AIGroup` | `AIFormationComponent` | AI entity class, AI component |
| `Prefabs/MP/Campaign/Assets/CampaignHQRadioBase.et` | `GenericEntity` | `SCR_AISmartActionComponent` | AI component |
| `Prefabs/MP/CombatOps/Cain/Group_USSR_Crew_3Members.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/MP/Modes/GameMode_Base.et` | `SCR_BaseGameMode` | `SCR_SpawnerAIGroupManagerComponent` | AI component |
| `Prefabs/Props/Military/Camps/BoardingLadder_01/BoardingLadder_US_01_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Props/Military/Camps/BoardingLadder_01/BoardingLadder_USSR_01_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Props/Military/Fortification/BarbedTape_Coil.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Props/Military/Fortification/BarbedTape_Coil_02/BarbedTape_Coil_02_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Props/Military/Sandbags/Sandbag_01_bunker_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent`, `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Props/Military/Sandbags/Sandbag_01_empty_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Props/Military/Sandbags/Sandbag_01_end_high_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Props/Military/Sandbags/Sandbag_01_long_high_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Props/Military/Sandbags/Sandbag_01_round_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Props/Military/Sandbags/Sandbag_01_round_high_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Props/Military/Sandbags/Sandbag_01_short_high_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Props/Military/Sandbags/Sandbag_01_single_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Props/Military/Sandbags/Sandbag_01_wall_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Props/Military/Sandbags/Sandbag_01_wall_solid_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Props/Military/Sandbags/Sandbag_Base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Props/Military/Training/Obstacles/ObstacleClimb_01.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Scenarios/SP01/SP01_Character_USSR_Officer.et` | `SCR_ChimeraCharacter` | `AIPathfindingComponent`, `ChimeraAIControlComponent` | AI component |
| `Prefabs/Scenarios/SP02/AS_SF_GROUP.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Scenarios/SP02/Group_USSR_Crew.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Scenarios/SP02/Group_USSR_SP02_LARGE.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Scenarios/SP02/SP02_EngineerA.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent` | AI component |
| `Prefabs/Scenarios/SP02/SP02_Officer.et` | `SCR_ChimeraCharacter` | `ChimeraAIControlComponent` | AI component |
| `Prefabs/Scenarios/SP02/US_Pilots.et` | `SCR_AIGroup` | — | AI entity class |
| `Prefabs/Structures/BuildingParts/Doors/Door_AircraftShelter_E_01/Door_AircraftShelter_E_01_Main_Left_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent`, `SCR_AISmartActionComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_AircraftShelter_E_01/Door_AircraftShelter_E_01_Main_Left_EXT_COV_B_green.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_AircraftShelter_E_01/Door_AircraftShelter_E_01_Main_Right_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent`, `SCR_AISmartActionComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_AircraftShelter_E_01/Door_AircraftShelter_E_01_Main_Right_EXT_COV_B_green.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_AircraftShelter_E_01/Door_AircraftShelter_E_01_Rear_Left_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_AircraftShelter_E_01/Door_AircraftShelter_E_01_Rear_Left_EXT_COV_B_green.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_AircraftShelter_E_01/Door_AircraftShelter_E_01_Rear_Right_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_AircraftShelter_E_01/Door_AircraftShelter_E_01_Rear_Right_EXT_COV_B_green.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_AircraftShelter_E_01/Door_AircraftShelter_E_01_Side_Left_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_AircraftShelter_E_01/Door_AircraftShelter_E_01_Side_Left_EXT_COV_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent`, `SCR_AISmartActionComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_AircraftShelter_E_01/Door_AircraftShelter_E_01_Side_Right_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_AircraftShelter_E_01/Door_AircraftShelter_E_01_Side_Right_EXT_COV_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Arch_A_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Arch_A_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Arch_Chapel_01_LEFT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Barn_E_01_LEFT.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Barn_E_01_RIGHT.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Barracks_LEFT_EXT_ST_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Barracks_RIGHT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Bars_A_LEFT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Base.et` | `GenericEntity` | `NavmeshCustomLinkComponent`, `SCR_AISmartActionComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_BoatShed_01_A_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_BoatShed_01_A_RIGHT_EXT_COV_B_weathered.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_BrickGate_01_LEFT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_BrickGate_01_RIGHT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_BrickGate_01_small_LEFT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_BrickWall_01_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_BrickWall_01_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_BrickWall_02_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_BrickWall_02_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Bunker_01_A_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Bunker_01_B_LEFT_SPE_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent`, `SCR_AISmartActionComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Bunker_01_B_RIGHT_SPE_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent`, `SCR_AISmartActionComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Bunker_02/DoorSet_Bunker_02_A_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Bunker_02/DoorSet_Bunker_02_A_RIGHT_EXT_ST_B.et` | `GenericEntity` | `SCR_AISmartActionComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Bunker_02/DoorSet_Bunker_02_A_RIGHT_INT_ST_B.et` | `GenericEntity` | `SCR_AISmartActionComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Bunker_SPS/Door_Bunker_SPS2M_A_RIGHT_SPE_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Bunker_SPS/Door_Bunker_SPS2M_B_LEFT_SPE_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Caravan_03/Door_Caravan_03_A_RIGHT_EXT_COV_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Castle_01_Tower_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Castle_01_Tower_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_ChangingCabin_01/Door_ChangingCabin_01_A_LEFT_EXT_COV_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_ChurchSmall_E_01_left_EXT_COV.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_ChurchSmall_E_01_right_EXT_COV.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_ConcretePlant_E_01_LEFT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_ConcretePlant_E_01_RIGHT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_ControlTower_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_ControlTower_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Cowshed_Left_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Cowshed_Right_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Ext_Arch_A_left.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Ext_Arch_A_right.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_FactoryHall_E_01_Elevator_Left_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_FactoryHall_E_01_Elevator_Right_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_FactoryHall_E_01_Garage_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_FactoryHall_E_01_Garage_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_FactoryHall_E_01_Sliding_Right_INT_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_FactoryHall_E_01_Supervisor_Left_INT_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_FishermanShed_01_Left_EXT_COV_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Fuelstation_A_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Fuelstation_A_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_GameProofFence_01_LEFT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Garage_E_01_A_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Garage_E_01_A_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Garage_E_02_A_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Garage_E_02_A_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Garage_E_02_A_SMALL_Left_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Garage_E_02_A_SMALL_Right_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Garage_E_03_A_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Garage_E_03_A_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Garage_E_04_A_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Garage_E_04_A_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Garage_E_05_A_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Garage_E_05_A_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Greenhouse_01_Right_EXT_ST_B_Base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_GuardHouse_03_A_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_GuardHouse_03_A_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_HarborCrane_01_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_HarborCrane_01_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Hayloft_01_woodgate_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Hayloft_01_woodgate_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Historical_B_LEFT_UNI_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Historical_B_RIGHT_UNI_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_House_Town_3I01/Door_House_Town_E_A_LEFT_EXT_COV_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_House_Town_3I01/Door_House_Town_E_A_RIGHT_EXT_COV_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_House_Town_3I01/Door_Village_E_B_LEFT_EXT_COV_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_House_Town_3I01/Door_Village_E_B_LEFT_INT_COV_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_House_Town_3I01/Door_Village_E_B_RIGHT_EXT_COV_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_House_Town_3I01/Door_Village_E_B_RIGHT_INT_COV_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_House_Town_E_2l02_E_A_Right_INT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_House_Town_E_A_Left_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_House_Town_E_A_Right_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_HouseAddon_Shed_E_L_EXT_COV_01.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_HouseAddon_Shed_E_R_EXT_COV_01.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_HouseAddon_Shed_E_R_EXT_COV_02.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_HouseWooden_E_A_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_HouseWooden_E_A_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Industrial_A_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Industrial_A_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Latrine_01_A_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_LatrineBeach_01/Door_LatrineBeach_01_A_LEFT_EXT_COV_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_LatrineBeach_01/Door_LatrineBeach_01_A_RIGHT_EXT_COV_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Lightbeacon_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Lighthouse_main_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Lighthouse_main_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Lighthouse_top_LEFT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Lighthouse_top_RIGHT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_LighthouseMedium_LEFT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_LighthouseMedium_RIGHT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Metal_01_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Metal_02_LEFT_INT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Metal_02_RIGHT_INT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Metal_A_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Metal_A_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalFence_USSR_01/Door_MetalFence_USSR_01_L_Long.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalFence_USSR_01/Door_MetalFence_USSR_01_R_Long.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalFence_USSR_01/Door_MetalFence_USSR_01_Short.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_01_Long_LEFT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent`, `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_01_Long_Right_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent`, `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_01_Short_LEFT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_01_Short_RIGHT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_01_Small_LEFT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_02_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_02_Short_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_02_Short_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_02_Small_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_03/Door_MetalGate_03_LEFT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_03/Door_MetalGate_03_RIGHT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_03/Door_MetalGate_03_Small_RIGHT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_04_LEFT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_04_peephole_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_04_RIGHT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_05/Door_MetalGate_05_LEFT_EXT_ST_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent`, `SCR_AISmartActionComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_05/Door_MetalGate_05_RIGHT_EXT_ST_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_05/Door_MetalGate_05_small_LEFT_EXT_ST_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent`, `SCR_AISmartActionComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_05/DoorSet_MetalGate_05_USSR.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_06/Door_MetalGate_06_LEFT_EXT_ST_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_06/Door_MetalGate_06_RIGHT_EXT_ST_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_06/Door_MetalGate_06_small_LEFT_EXT_ST_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_USSR_02/Door_MetalGate_USSR_02_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_USSR_02/Door_MetalGate_USSR_02_LEFT_EXT_COV_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_USSR_02/Door_MetalGate_USSR_02_RIGHT_EXT_COV_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGate_USSR_02/Door_MetalGate_USSR_02_small_LEFT_EXT_COV_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGateOrnate_01_LEFT_EXT_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalGateOrnate_01_RIGHT_EXT_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalWall_01_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_MetalWall_01_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Mountain_A_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Mountain_A_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Netfence_01/Door_NetFence_01_01_RIGHT_EXT_ST_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Netfence_01/Door_NetFence_01_02_LEFT_EXT_ST_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Netfence_01/Door_NetFence_01_02_RIGHT_EXT_ST_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_NetFence_02_LEFT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_NetFence_02_RIGHT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_NetFence_02_S_RIGHT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_NetFence_02_Small_RIGHT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_NetFence_05/Door_NetFence_05_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_NetFence_05/Door_NetFence_05_gate_short_wide_LEFT_EXT_ST_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_NetFence_05/Door_NetFence_05_gate_short_wide_RIGHT_EXT_ST_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_NetFence_05/Door_NetFence_05_gate_tall_wide_LEFT_EXT_ST_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_NetFence_05/Door_NetFence_05_gate_tall_wide_RIGHT_EXT_ST_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Office_E_Balcony_Left_SPE_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Office_E_Balcony_Right_SPE_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Passage_01_Left_EXT_COV_B_Base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Passage_01_Right_EXT_COV_B_Base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Passage_02_Left_EXT_COV_B_Base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Passage_02_Right_EXT_COV_B_Base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_PhoneBooth_E_01.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_PierShed_01_A_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_PierShed_01_A_LEFT_EXT_COV_B_weathered.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_PierShed_01_A_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_PierShed_01_A_RIGHT_EXT_COV_B_weathered.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_PrisonCell_E_A_Left_INT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Sawmill_E_01_A_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Sawmill_E_01_A_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Services_E_A_EXT_LEFT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Services_E_A_EXT_RIGHT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Services_E_A_INT_LEFT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Services_E_A_INT_RIGHT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Shed_01_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Shed_02_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Shed_02_EXT_COV_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Shed_06/Door_Shed_06_A_RIGHT_EXT_COV_B_blue.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Shed_06/Door_Shed_06_A_RIGHT_EXT_COV_B_gray.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Shed_06/Door_Shed_06_A_RIGHT_EXT_COV_B_red.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_ShopModern_E_bars_LEFT_A.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_ShopModern_E_bars_RIGHT_A.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_TinWall_01_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_TinWall_01_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_TinWall_01_Small_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_ToiletStall_01/Door_ToiletStall_01_A_RIGHT_INT_COV_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Villa_E_A_LEFT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Villa_E_A_RIGHT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_LEFT_EXT_COV_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_LEFT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_LEFT_EXT_ST_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_LEFT_EXT_ST_M1_beige.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_LEFT_INT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_LEFT_INT_COV_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_LEFT_INT_COV_M2.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_LEFT_INT_COV_M3.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_LEFT_INT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_LEFT_INT_ST_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_RIGHT_EXT_COV_B_beige.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_RIGHT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_RIGHT_EXT_ST_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_RIGHT_EXT_ST_M1_beige.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_RIGHT_INT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_RIGHT_INT_COV_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_RIGHT_INT_COV_M2.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_RIGHT_INT_COV_M3.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_RIGHT_INT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_A_RIGHT_INT_ST_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_B_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_B_LEFT_EXT_COV_M2_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_B_LEFT_INT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_B_LEFT_INT_COV_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_B_LEFT_INT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_B_LEFT_INT_ST_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_B_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_B_RIGHT_EXT_COV_M2_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_B_RIGHT_INT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_B_RIGHT_INT_COV_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_B_RIGHT_INT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Village_E_B_RIGHT_INT_ST_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_WireMesh_01_LEFT_INT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Wood_Historical_Big_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Wood_Historical_Big_RIGHT_INT_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Wood_Historical_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Wood_Historical_LEFT_INT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Wood_Historical_LEFT_INT_COV_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Wood_Historical_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Wood_Historical_RIGHT_INT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_Wood_Historical_RIGHT_INT_COV_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_WoodenFence_01_RIGHT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_WoodenFence_03_RIGHT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_WoodenFence_04_01_RIGHT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_WoodenFence_04_02_LEFT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_WoodenFence_04_02_RIGHT_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_WoodenFenceOld_01_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_WoodenWall_01_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_WoodenWall_01_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_WoodenWall_02_LEFT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Door_WoodenWall_02_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Arch_A_EXT_B_Base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Barracks_01_EXT_brown.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Barracks_01_INT.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Bars_L_EXT_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Doorset_Bunker_01_B_SPE_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent`, `SCR_AISmartActionComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Cowshed_L_EXT_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Cowshed_R_EXT_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_DoorSet_MetalGate_02_Base.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_FishermanShed_01_L_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Fuelstation_01_L_EXT_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Fuelstation_01_R_EXT_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Garage_E_02_EXT.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_MetalGate_01_Long.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_MetalGate_01_Short.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_MetalGate_01_Small.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_MetalWall_01_Gate.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_MetalWall_01_Gate_Single.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_NetFence_01_Gate_01_Base.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_NetFence_01_Gate_02_base.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_NetFence_02_Gate_01.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_NetFence_02_Gate_S.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_NetFence_02_Gate_Small.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_PrisonCell_L_EXT_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_TinWall_01_Gate.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_TinWall_01_Gate_Small.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_L_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_L_EXT_COV_B_beige.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_L_EXT_COV_B_brown.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_L_EXT_COV_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_L_EXT_COV_M1_beige.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_L_EXT_COV_M1_brown.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_L_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_L_EXT_ST_B_beige.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_L_EXT_ST_B_brown.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_L_EXT_ST_M2.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_L_EXT_ST_M2_beige.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_L_EXT_ST_M2_brown.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_L_EXT_ST_M3.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_L_EXT_ST_M3_beige.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_L_EXT_ST_M3_brown.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_R_EXT_ST_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_R_EXT_ST_B_beige.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_R_EXT_ST_B_brown.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_R_EXT_ST_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_R_EXT_ST_M1_beige.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_Village_E_01_R_EXT_ST_M1_brown.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_WoodenFence_01_Gate.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_WoodenFence_03_Gate.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_WoodenWall_01_Gate.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/DoorSet_WoodenWall_02_Gate.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/Hatch_CoastalBattery_USSR_01_tower/Hatch_CoastalBattery_USSR_01_tower.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/HatchDoor_HarborCrane_RIGHT_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/HatchDoor_Lightbeacon_L_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/HatchDoor_Lightbeacon_L_EXT_COV_B_Camouflage.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/HatchDoor_Lightbeacon_L_EXT_COV_M1.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/HatchDoor_Lightbeacon_L_INT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Doors/HatchDoor_Roof_01/HatchDoor_Roof_01_EXT_COV_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Entry/ConcreteStairs_02_SideSquareWide.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Industrial/ConcretePlant_E_01_Wall.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_Antenna_BARS_01/Ladder_Antenna_BARS_01_base.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_ApartmentBuilding_2I02/Ladder_ApartmentBuilding_2I02_1230.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_ApartmentBuilding_2I02/Ladder_ApartmentBuilding_2I02_337_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_ApartmentBuilding_2I02/Ladder_ApartmentBuilding_2I02_860_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_ApartmentBuilding_3I01/Ladder_ApartmentBuilding_3I01_1275_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_ApartmentBuilding_3I01/Ladder_ApartmentBuilding_3I01_350_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_ApartmentBuilding_5I01/Ladder_ApartmentBuilding_5I01_1400_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_ApartmentBuilding_5I01/Ladder_ApartmentBuilding_5I01_294_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_ApartmentBuilding_5I01/Ladder_ApartmentBuilding_5I01_465_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_ApartmentBuilding_5I01/Ladder_ApartmentPrefab_5I01_400_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_Bunker_SPS/Ladder_Bunker_SPS_B_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_CablewayWooden_01/Ladder_CablewayWooden_01_600.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_Church_Ruin_02/Ladder_Church_Ruin_02_556.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_ChurchRuin_01/Ladder_ChurchRuin_01_555.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_ChurchSmall_E_435_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_ChurchSmall_E_465_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_CoalLoader_01/Ladder_CoalLoader_BridgeTrans_1500.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_CoalLoader_01/Ladder_CoalLoader_crane01_1044.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_CoalLoader_01/Ladder_CoalLoader_crane01_404.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_CoalLoader_01/Ladder_CoalLoader_crane01_595.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_CoalLoader_01/Ladder_CoalLoader_crane01_924.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_CoalSilo_01/Ladder_CoalSilo_01_358.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_CoastalBattery_USSR_01/Ladder_CoastalBattery_USSR_01_345.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_CoastalBattery_USSR_01/Ladder_CoastalBattery_USSR_01_630.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_CoastalBattery_USSR_01/Ladder_CoastalBattery_USSR_01_645.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_ControlTower_E_01_Long.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_ControlTower_E_01_Short.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_DieselPowerPlant_01/Ladder_DieselPowerPlant_01_322_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_DieselPowerPlant_01/Ladder_DieselPowerPlant_01_386_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_DieselPowerPlant_01/Ladder_DieselPowerPlant_01_866_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_GantryCrane_03/Ladder_GantryCrane_03_380_base.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_GantryCrane_03/Ladder_GantryCrane_03_380_leftExit.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_Garage_02/Ladder_Garage_02_555_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_HarborCrane_180_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_HarborCrane_379_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_HarborCrane_645_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_HospitalMilitary_01/Ladder_HospitalMilitary_01_1155_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_Lighthouse/Ladder_Lighthouse_2510_B_base.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_Metal_612_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_Metal_900_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_MooringMast_01/Ladder_MooringMast_01_A.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_MooringMast_01/Ladder_MooringMast_01_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_MooringMast_01/Ladder_MooringMast_01_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_Office_E_01_317_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_Pier_520_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_Powerline_HV_USSR_01/Ladder_Powerline_HV_USSR_01_end_v3_base.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_ProductPipeline_01_480_B/Ladder_ProductPipeline_01_480_B_base.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_RecreationCenter_01/Ladder_RecreationCenter_01_134.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_RecreationCenter_01/Ladder_RecreationCenter_01_153.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_RecreationCenter_01/Ladder_RecreationCenter_01_317.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_RecreationCenter_01/Ladder_RecreationCenter_01_522.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_RecreationCenter_01/Ladder_RecreationCenter_01_568.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_RecreationCenter_01/Ladder_RecreationCenter_01_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_Silo_02_1472_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_SiloSawmill_712_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_TransformerStation_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_WatchtowerRange_USSR_01/Ladder_WatchtowerRange_USSR_01.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_WaterTower_02/Ladder_WaterTower_02_2150_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_WaterTower_02/Ladder_WaterTower_02_900_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_Wooden_456_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Ladders/Ladder_Wooden_456_B_2.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Windows/Win_Historical_A/WinCasement_Historical_A_72x225_10_LEFT_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/BuildingParts/Windows/Win_Historical_A/WinCasement_Historical_A_72x225_10_RIGHT_B.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Core/Ladder_Base.et` | `GenericEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Core/Wall_Base.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Core/Wall_Gate_Base.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Cultural/Castles/Castle_01_Bridge.et` | `SCR_DestructibleBuildingEntity` | `RoadNetworkBridgeComponent` | AI component |
| `Prefabs/Structures/Cultural/Castles/Castle_01_Bridge_wide.et` | `SCR_DestructibleBuildingEntity` | `RoadNetworkBridgeComponent` | AI component |
| `Prefabs/Structures/Cultural/Castles/Castle_01_Tower.et` | `SCR_DestructibleBuildingEntity` | `NavmeshCustomLinkComponent`, `SCR_AISmartActionComponent` | AI component |
| `Prefabs/Structures/Forest/DeerStands/DeerStand_01.et` | `SCR_DestructibleBuildingEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Industrial/Containers/Silos/Silo_02/Silo_02_Base.et` | `SCR_DestructibleBuildingEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Industrial/Containers/Silos/Silo_02/Silo_02_red_yellow.et` | `SCR_DestructibleBuildingEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Industrial/Houses/Office_06/BuildingAddons/Ladder_Office_06_950_B.et` | `GameEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Industrial/Houses/Office_E_01/Office_E_01.et` | `SCR_DestructibleBuildingEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Industrial/Houses/Office_E_01/Office_E_01_base.et` | `SCR_DestructibleBuildingEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Structures/Industrial/Houses/Office_E_01/Office_E_01_ENP.et` | `SCR_DestructibleBuildingEntity` | `NavmeshCustomLinkComponent`, `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Structures/Industrial/Houses/Office_E_01/Office_E_01_tutorial.et` | `SCR_DestructibleBuildingEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Industrial/Sheds/ShedMetal_02/HouseAddons/ShedMetal_02_BackWall.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Industrial/Sheds/ShedMetal_02/HouseAddons/ShedMetal_02_LeftWall.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Industrial/Sheds/ShedMetal_02/HouseAddons/ShedMetal_02_RightWall.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Industrial/Sheds/ShedMetal_02/HouseAddons/ShedMetal_02_Short_BackWall.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Industrial/Sheds/ShedMetal_02/HouseAddons/ShedMetal_02_Wall_base.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Infrastructure/Barriers/BarGate_01/BarGate_01_bar_base.et` | `GenericEntity` | `NavmeshCustomLinkComponent`, `SCR_AISmartActionComponent`, `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Structures/Infrastructure/Bridges/ConcreteBridge_01/ConcreteBridge_01_Narrow_Base.et` | `SCR_DestructibleBuildingEntity` | `RoadNetworkBridgeComponent` | AI component |
| `Prefabs/Structures/Infrastructure/Bridges/ConcreteBridge_01/ConcreteBridge_01_Narrow_Long_Base.et` | `SCR_DestructibleBuildingEntity` | `RoadNetworkBridgeComponent` | AI component |
| `Prefabs/Structures/Infrastructure/Bridges/ConcreteBridge_01/ConcreteBridge_01_Narrow_Long_PillarBig.et` | `SCR_DestructibleBuildingEntity` | `RoadNetworkBridgeComponent` | AI component |
| `Prefabs/Structures/Infrastructure/Bridges/ConcreteBridge_01/ConcreteBridge_01_Narrow_Long_PillarSmall.et` | `SCR_DestructibleBuildingEntity` | `RoadNetworkBridgeComponent` | AI component |
| `Prefabs/Structures/Infrastructure/Bridges/ConcreteBridge_01/ConcreteBridge_01_Narrow_PillarSmall.et` | `SCR_DestructibleBuildingEntity` | `RoadNetworkBridgeComponent` | AI component |
| `Prefabs/Structures/Infrastructure/Bridges/ConcreteBridge_01/ConcreteBridge_01_Wide_Base.et` | `SCR_DestructibleBuildingEntity` | `RoadNetworkBridgeComponent` | AI component |
| `Prefabs/Structures/Infrastructure/Towers/TransmitterTower_01/TransmitterTower_01_base.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Infrastructure/Towers/TransmitterTower_01/TransmitterTower_01_medium_base.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Military/Airport/MooringMast_01/MooringMast_01.et` | `SCR_DestructibleBuildingEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Military/Bunkers/AircraftShelter_E_01/AircraftShelter_E_01_camo_v2.et` | `SCR_DestructibleBuildingEntity` | `NavmeshCustomLinkComponent`, `SCR_AISmartActionComponent` | AI component |
| `Prefabs/Structures/Military/Bunkers/AmmoDump_E_01/AmmoDump_E_01_cover.et` | `SCR_DestructibleBuildingEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Military/Houses/Barracks_01/Barracks_01_military_base.et` | `SCR_DestructibleBuildingEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Structures/Military/Houses/GuardBox_01/GuardBox_01_Base.et` | `SCR_DestructibleBuildingEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Structures/Military/Houses/GuardHouse_01/GuardHouse_01_base.et` | `SCR_DestructibleBuildingEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Structures/Military/Houses/GuardHouse_02/GuardHouse_02_base.et` | `SCR_DestructibleBuildingEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Structures/Military/Houses/GuardHouse_03/GuardHouse_03_base.et` | `SCR_DestructibleBuildingEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Structures/Military/Houses/GuardTower_01/GuardTower_01_base.et` | `SCR_DestructibleBuildingEntity` | `NavmeshCustomLinkComponent`, `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Structures/Military/Houses/GuardTower_USSR_01/GuardTower_USSR_01_base.et` | `SCR_DestructibleBuildingEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Structures/Ruins/HouseRuins/HouseRuin_01/HouseRuin_01_Corner.et` | `SCR_DestructibleBuildingEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Ruins/HouseRuins/HouseRuin_01/HouseRuin_01_Wall.et` | `SCR_DestructibleBuildingEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/BarbedWire/BarbedTape_01/BarbedTape_01_base.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/BarbedWire/NetFence_USSR_01/NetFence_USSR_01_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_4m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_4m_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_4m_House_Mountain_E_1I01.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_4m_House_Town_E_2I03.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_4m_House_Village_E_1I03.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_4m_House_Village_E_1I04.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_4m_House_Village_E_1L02.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_4m_House_Village_E_1L03.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_4m_House_Village_E_1L03_yellow.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_base.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_House_Mountain_E_1I01.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_House_Town_2I03.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_House_Village_E_1I03.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_House_Village_E_1I04.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_House_Village_E_1L02.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_House_Village_E_1L03.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_House_Village_E_1L03_yellow.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_small.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_small_base.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_small_House_Mountain_E_1I01.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_small_House_Town_E_2I03.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_small_House_Village_E_1I03.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_small_House_Village_E_1I04.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_small_House_Village_E_1L02.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_small_House_Village_E_1L03.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/BrickGate_01_small_House_Village_E_1L03_yellow.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/dst/BrickGate_01_4m_dst_01_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickGate_01/dst/BrickGate_01_4m_dst_02_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_01/BrickWall_01_2m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_01/BrickWall_01_2m_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_01/BrickWall_01_4m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_01/BrickWall_01_4m_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_01/BrickWall_01_4m_Corner.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_01/BrickWall_01_4m_Corner_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_01/BrickWall_01_8m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_01/BrickWall_01_8m_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_01/BrickWall_01_8m_white.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_01/BrickWall_01_Base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_01/BrickWall_01_Gate.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_01/BrickWall_01_Gate_white.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_01/BrickWall_01_Pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_01/BrickWall_01_Pole_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_01/BrickWall_01_Pole_white.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_01/BrickWall_01_white_2m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_01/BrickWall_01_white_4m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_01/BrickWall_01_white_4m_Corner.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_01/Dst/BrickWall_01_Dst_01_Base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_02/BrickWall_02_2m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_02/BrickWall_02_4m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_02/BrickWall_02_8m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_02/BrickWall_02_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_02/BrickWall_02_Gate.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_02/BrickWall_02_Gate_base.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_02/BrickWall_02_Gate_weathered.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_02/BrickWall_02_Pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_02/BrickWall_02_Pole_weathered.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_02/BrickWall_02_weathered_2m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_02/BrickWall_02_weathered_4m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_02/BrickWall_02_weathered_8m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_02/dst/BrickWall_02_gate_dst_01_base.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_02/dst/BrickWall_02_gate_dst_02_base.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWall_04/BrickWall_04_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_2m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_2m_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_4m_A.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_8m_A.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_8m_B.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_8m_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_Base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_brown_2m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_brown_4m_A.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_brown_8m_A.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_brown_8m_B.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_D.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_D_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_D_brown.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_D_old.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_D_white.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_old_2m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_old_4m_A.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_old_8m_A.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_old_8m_B.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_old_Pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_Pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_Pole_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_Pole_brown.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_Pole_white.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_white_2m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_white_4m_A.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_white_8m_A.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Brick/BrickWallOld_01/BrickWallOld_01_white_8m_B.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Concrete/ConcreteWall_01/ConcreteWall_01_3m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Concrete/ConcreteWall_01/ConcreteWall_01_6m_A.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Concrete/ConcreteWall_01/ConcreteWall_01_6m_B.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Concrete/ConcreteWall_01/ConcreteWall_01_6m_D_A.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Concrete/ConcreteWall_01/ConcreteWall_01_6m_D_B.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Concrete/ConcreteWall_01/ConcreteWall_01_Base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Concrete/ConcreteWall_01/ConcreteWall_01_Pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Concrete/ConcreteWall_02/ConcreteWall_02_Base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Concrete/ConcreteWall_USSR_01/ConcreteWall_USSR_01_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Concrete/SilageWall_01/SilageWall_01_5m.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Concrete/SilageWall_01/SilageWall_01_5m_D.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Concrete/SilageWall_01/SilageWall_01_5m_M1.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Concrete/SilageWall_01/SilageWall_01_base.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Concrete/SilageWall_01/SilageWall_01_D.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Concrete/SilageWall_01/SilageWall_01_Pole.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Concrete/SilageWall_02/SilageWall_02_base.et` | `StaticModelEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Crashbarrier/CrashBarrier_01/CrashBarrier_01_Base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Crashbarrier/CrashBarrier_01/CrashBarrier_01_End.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Crashbarrier/CrashBarrier_01/CrashBarrier_01_End2.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Crashbarrier/CrashBarrier_01/CrashBarrier_01_Start.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Crashbarrier/CrashBarrier_01/CrashBarrier_01_Start2.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Metal/MetalFence_USSR_01/MetalFence_USSR_01_4m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Metal/MetalFence_USSR_01/MetalFence_USSR_01_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Metal/MetalFenceDecorative_E_02/MetalFenceDecorative_E_02_6m_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Metal/MetalFenceDecorative_E_02/MetalFenceDecorative_E_02_pole_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Metal/MetalWall_01/MetalWall_01_3m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Metal/MetalWall_01/MetalWall_01_3m_D.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Metal/MetalWall_01/MetalWall_01_3m_End.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Metal/MetalWall_01/MetalWall_01_9m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Metal/MetalWall_01/MetalWall_01_Base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Metal/MetalWall_01/MetalWall_01_D.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Metal/TinWall_01/TinWall_01_6m_Pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Net/FootballNetFence_01/FootballNetFence_01_15m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Net/GameProofFence_01/GameProofFence_01_Pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Net/NetFence_01/NetFence_01_Pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Net/NetFence_01/NetFence_01_Pole_Metal.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Net/NetFence_02/NetFence_02_D.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Net/NetFence_02/NetFence_02_Pole_A.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Net/NetFence_02/NetFence_02_Pole_B.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Net/NetFence_03/NetFence_03_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Net/NetFence_04/NetFence_04_2m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Net/NetFence_04/NetFence_04_4m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Net/NetFence_04/NetFence_04_4m_D.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Net/NetFence_04/NetFence_04_8m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Net/NetFence_04/NetFence_04_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Net/NetFence_04/NetFence_04_D.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Net/NetFence_05/NetFence_05_short_6m_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Net/NetFence_05/NetFence_05_short_pole_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Net/NetFence_05/NetFence_05_tall_6m_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Net/NetFence_05/NetFence_05_tall_pole_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_01/PipeRailing_01_6m_Old.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_01/PipeRailing_01_Base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_01/PipeRailing_01_D.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_01/PipeRailing_01_D_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_01/PipeRailing_01_D_darkred.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_01/PipeRailing_01_D_grey.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_01/PipeRailing_01_darkred_6m_Old.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_01/PipeRailing_01_grey_6m_Old.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_01/PipeRailing_01_Pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_01/PipeRailing_01_Pole_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_01/PipeRailing_01_Pole_darkred.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_01/PipeRailing_01_Pole_grey.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_02/PipeRailing_02.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_02/PipeRailing_02_3m_Old.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_02/PipeRailing_02_6m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_02/PipeRailing_02_6m_Old.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_02/PipeRailing_02_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_02/PipeRailing_02_Corner_Narrow.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_02/PipeRailing_02_Corner_Wide.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_02/PipeRailing_02_End.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_02/PipeRailing_02_Short.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_03/PipeRailing_03_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_03/PipeRailing_03_V2_End.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_04/PipeRailing_04_6m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeRailing_04/PipeRailing_04_Base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeWall_01/PipeWall_01_4M_V1.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeWall_01/PipeWall_01_4M_V2.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeWall_01/PipeWall_01_8M_V1.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeWall_01/PipeWall_01_8M_V2.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeWall_01/PipeWall_01_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pipe/PipeWall_01/PipeWall_01_end.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pole/PoleFence_01/PoleFence_01_3m_D.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pole/PoleFence_01/PoleFence_01_Base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pole/PoleFence_01/PoleFence_01_D.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pole/PoleFence_01/PoleFence_01_Pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pole/PoleFence_02/PoleFence_02_Base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pole/PoleFence_02/PoleFence_02_D.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Pole/PoleFence_02/PoleFence_02_Pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Stone/StoneWall_01/StoneWall_01_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Stone/StoneWall_02/StoneWall_02_4m_v2.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Stone/StoneWall_02/StoneWall_02_base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Stone/StoneWall_02/StoneWall_02_d.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Stone/StoneWall_02/StoneWall_02_end.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Stone/StoneWall_02/StoneWall_02_pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenFence_01/WoodenFence_01_2m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenFence_01/WoodenFence_01_4m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenFence_01/WoodenFence_01_8m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenFence_01/WoodenFence_01_Base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenFence_01/WoodenFence_01_Pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenFence_02/WoodenFence_02_Pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenFence_03/WoodenFence_03_Pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenFence_04/WoodenFence_04_4m_Pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenFenceOld_01/WoodenFenceOld_01_pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenRural_01/WoodenRural_01_Pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenWall_01/WoodenWall_01_2m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenWall_01/WoodenWall_01_4m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenWall_01/WoodenWall_01_8m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenWall_01/WoodenWall_01_Base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenWall_01/WoodenWall_01_Pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenWall_01/WoodenWall_01_red_2m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenWall_01/WoodenWall_01_red_4m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenWall_01/WoodenWall_01_red_8m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenWall_01/WoodenWall_01_weathered_2m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenWall_01/WoodenWall_01_weathered_4m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenWall_01/WoodenWall_01_weathered_8m.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenWall_02/WoodenWall_02_4m_B.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenWall_02/WoodenWall_02_Base.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Structures/Walls/Wooden/WoodenWall_02/WoodenWall_02_Pole.et` | `SCR_DestructibleEntity` | `NavmeshCustomLinkComponent` | AI component |
| `Prefabs/Systems/Compositions/PatrolPoint/PatrolPoint_base.et` | `GenericEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Systems/Compositions/PatrolPoint/PatrolPoint_LoiterPoint.et` | `GenericEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Systems/Compositions/PatrolPoint/PatrolPoint_LoiterPoint_LeanLeft.et` | `GenericEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Systems/Compositions/PatrolPoint/PatrolPoint_LoiterPoint_LeanRight.et` | `GenericEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Systems/Compositions/PatrolPoint/PatrolPoint_ObservationPoint.et` | `GenericEntity` | `SCR_AISmartActionSentinelComponent` | AI component |
| `Prefabs/Vehicles/Core/Aircraft_hardpoint_base.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Vehicles/Core/Helicopter_Base.et` | `Vehicle` | `SCR_AIVehicleUsageComponent`, `SCR_VehiclePerceivableComponent` | AI component |
| `Prefabs/Vehicles/Core/TrackedVehicle_Base.et` | `Vehicle` | `AICarMovementComponent`, `SCR_VehiclePerceivableComponent` | AI component |
| `Prefabs/Vehicles/Core/Vehicle_Base.et` | `Vehicle` | `AIKnowledgeComponent`, `ChimeraAIPathfindingComponent`, `SCR_AIVehicleUsageComponent`, `SCR_VehiclePerceivableComponent` | AI component |
| `Prefabs/Vehicles/Core/Wheeled_APC_Base.et` | `Vehicle` | `AICarMovementComponent`, `ChimeraAIPathfindingComponent`, `ChimeraAIVehicleControlComponent`, `SCR_VehiclePerceivableComponent` | AI component |
| `Prefabs/Vehicles/Core/Wheeled_Base.et` | `Vehicle` | `AICarMovementComponent`, `ChimeraAIPathfindingComponent`, `ChimeraAIVehicleControlComponent`, `SCR_AIVehicleUsageComponent`, `SCR_VehiclePerceivableComponent` | AI component |
| `Prefabs/Vehicles/Core/Wheeled_Car_Base.et` | `Vehicle` | `AICarMovementComponent`, `ChimeraAIPathfindingComponent`, `ChimeraAIVehicleControlComponent` | AI component |
| `Prefabs/Vehicles/Core/Wheeled_Truck_Base.et` | `Vehicle` | `AICarMovementComponent`, `ChimeraAIPathfindingComponent`, `ChimeraAIVehicleControlComponent` | AI component |
| `Prefabs/Vehicles/Generic/VehParts/TPKU/TPKU_turret_base.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Vehicles/Helicopters/Mi8MT/Mi8_base.et` | `Vehicle` | `SCR_VehiclePerceivableComponent` | AI component |
| `Prefabs/Vehicles/Helicopters/Mi8MT/VehParts/WeapSystems/Mi8MT_Hardpoints_base.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Vehicles/Helicopters/Mi8MT/VehParts/WeapSystems/Mi8MT_PKMT_mount_base.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Vehicles/Helicopters/Mi8MT/VehParts/WeapSystems/Mi8MT_PKMT_mount_front.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Vehicles/Helicopters/Mi8MT/VehParts/WeapSystems/Mi8MT_PKMT_mount_rear.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Vehicles/Helicopters/UH1H/UH1H_base.et` | `Vehicle` | `SCR_VehiclePerceivableComponent` | AI component |
| `Prefabs/Vehicles/Helicopters/UH1H/VehParts/WeapSystems/M260Carrier/UH1H_M260_Carrier_combined_base.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Vehicles/Helicopters/UH1H/VehParts/WeapSystems/UH1H_M60D_gunner_base.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/BRDM2/BRDM2_base.et` | `Vehicle` | `AICarMovementComponent`, `ChimeraAIVehicleControlComponent`, `SCR_VehiclePerceivableComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/BRDM2/VehParts/Turrets/BRDM2_turret.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/BRDM2/VehParts/Turrets/BRDM2_turret_commander.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/BTR70/BTR70_Base.et` | `Vehicle` | `SCR_VehiclePerceivableComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/BTR70/VehParts/Turret/BTR70_Turret.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/BTR70/VehParts/Turret/BTR70_turret_commander.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/BTR70/VehParts/Turret/PeriscopeDummy_base.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/LAV25/LAV25_base.et` | `Vehicle` | `AICarMovementComponent`, `ChimeraAIVehicleControlComponent`, `SCR_VehiclePerceivableComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/LAV25/VehParts/Turret/LAV25_sight_commander.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/LAV25/VehParts/Turret/LAV25_turret_base.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/M151A2/M151A2.et` | `Vehicle` | `AICarMovementComponent`, `ChimeraAIVehicleControlComponent`, `SCR_VehiclePerceivableComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/M923A1/M923A1.et` | `Vehicle` | `SCR_VehiclePerceivableComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/M998/Humr_base.et` | `Vehicle` | `AICarMovementComponent`, `ChimeraAIPathfindingComponent`, `ChimeraAIVehicleControlComponent`, `SCR_VehiclePerceivableComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/S105/S105_base.et` | `Vehicle` | `AICarMovementComponent`, `ChimeraAIVehicleControlComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/S1203/S1203_base.et` | `Vehicle` | `AICarMovementComponent`, `ChimeraAIVehicleControlComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/T601/T601_base.et` | `Vehicle` | `AICarMovementComponent`, `SCR_VehiclePerceivableComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/UAZ452/UAZ452_base.et` | `Vehicle` | `SCR_VehiclePerceivableComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/UAZ469/UAZ469_base.et` | `Vehicle` | `AICarMovementComponent`, `ChimeraAIVehicleControlComponent`, `SCR_VehiclePerceivableComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/UAZ469/VehParts/WeapMounts/UAZ469_weapon_mount_6T5_base.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/UAZ469/VehParts/WeapMounts/UAZ469_weapon_mount_base.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/UAZ469/VehParts/WeapMounts/UAZ469_weapon_mount_UK59_base.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/Ural4320/Ural4320.et` | `Vehicle` | `SCR_VehiclePerceivableComponent` | AI component |
| `Prefabs/Vehicles/Wheeled/V2101/V2101_base.et` | `Vehicle` | `AICarMovementComponent`, `ChimeraAIVehicleControlComponent` | AI component |
| `Prefabs/Weapons/Ammo/Ammo_Flare_30mm_RSP30_Base.et` | `Projectile` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Ammo/Ammo_Flare_40mm_M583A1_White.et` | `Projectile` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Ammo/Ammo_Flare_40mm_M661_Green.et` | `Projectile` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Ammo/Ammo_Flare_40mm_M662_Red.et` | `Projectile` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Ammo/Ammo_Flare_40mm_StarParachute_Base.et` | `Projectile` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Ammo/Ammo_Flare_40mm_VG40OP_White.et` | `Projectile` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Ammo/Ammo_Grenade_HE_M406.et` | `Projectile` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Ammo/Ammo_Grenade_Smoke_US_base.et` | `Projectile` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Ammo/Ammo_Rocket_PG22.et` | `Projectile` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Ammo/Ammo_Rocket_RPG75.et` | `Projectile` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Core/Ammo_GrenadeLauncher_Base.et` | `Projectile` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Core/Ammo_Rocket_Base.et` | `Projectile` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Core/FragGrenade_Base.et` | `GenericEntity` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Core/Magazine_Base.et` | `GenericEntity` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Core/Mortar_Base.et` | `Turret` | `AITurretAimingComponent`, `SCR_AIStaticArtilleryVehicleUsageComponent`, `TurretComponent` | AI component |
| `Prefabs/Weapons/Core/Tripod_Base.et` | `Turret` | `SCR_AIVehicleUsageComponent` | AI component |
| `Prefabs/Weapons/Core/Turret_Base.et` | `Turret` | `AITurretAimingComponent` | AI component |
| `Prefabs/Weapons/HeavyWeapons/HMG_M2HB_pintle.et` | `GenericEntity` | `TurretComponent` | AI component |
| `Prefabs/Weapons/HeavyWeapons/HMG_M2HB_pintle_M1025.et` | `GenericEntity` | `TurretComponent` | AI component |
| `Prefabs/Weapons/HeavyWeapons/HMG_M2HB_pintle_M151A2.et` | `GenericEntity` | `TurretComponent` | AI component |
| `Prefabs/Weapons/Magazines/Box_127x99_M2_100rnd_Base.et` | `GenericEntity` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Magazines/Box_145x114_KPVT_50rnd_Base.et` | `GenericEntity` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Magazines/Box_556x45_M249_200rnd_base.et` | `GenericEntity` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Magazines/Box_762x51_M60_100rnd_Base.et` | `GenericEntity` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Magazines/Box_762x51_M60_500rnd_Base.et` | `GenericEntity` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Magazines/Box_762x54_PK_100rnd_Base.et` | `GenericEntity` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Magazines/Box_762x54_PK_250rnd_Base.et` | `GenericEntity` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Magazines/Magazine_762x51_M14_20rnd_Base.et` | `GenericEntity` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Magazines/Magazine_762x54_SVD_10rnd_Base.et` | `GenericEntity` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Magazines/Magazine_9x18_PM_8rnd_Base.et` | `GenericEntity` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Magazines/Magazine_9x19_M9_15rnd_Base.et` | `GenericEntity` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Magazines/Magazine_M240_Coax/Box_762x51_M240_coax_200rnd_Base.et` | `GenericEntity` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Magazines/Magazine_M242/Box_25x137_M242_150rnd_HEIT_Base.et` | `GenericEntity` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Magazines/Magazine_M242/Box_25x137_M242_60rnd_APDST_base.et` | `GenericEntity` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Magazines/NSV/Box_127x108_NSV_50rnd_Base.et` | `GenericEntity` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Magazines/SmokeLauncher_LAV25_L8A1_Magazine.et` | `GenericEntity` | `AICombatPropertiesComponent` | AI component |
| `Prefabs/Weapons/Mortars/2B14/Mortar_2B14.et` | `Turret` | `SCR_AIStaticArtilleryVehicleUsageComponent`, `TurretComponent` | AI component |
| `Prefabs/Weapons/Mortars/M252/Mortar_M252.et` | `Turret` | `SCR_AIStaticArtilleryVehicleUsageComponent`, `TurretComponent` | AI component |
| `Prefabs/Weapons/Tripods/6T7/Tripod_6T7_base.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Weapons/Tripods/6T7/Tripod_6T7_NSV.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Weapons/Tripods/6T7/Tripod_6T7_NSV_SPP.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Weapons/Tripods/Tripod_6T5.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Weapons/Tripods/Tripod_6T5_PKM.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Weapons/Tripods/Tripod_6T5_PKMN.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Weapons/Tripods/Tripod_6T5_PKMN_1P29.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Weapons/Tripods/Tripod_M122_MG_M60.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Weapons/Tripods/Tripod_M3.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/Weapons/Tripods/Tripod_M3_M2HB.et` | `Turret` | `TurretComponent` | AI component |
| `Prefabs/World/Game/PerceptionManager.et` | `PerceptionManager` | — | AI entity class |
| `PrefabsEditable/Auto/AI/Waypoints/E_AIWaypoint_ArtillerySupport.et` | `SCR_AIWaypointArtillerySupport` | — | AI entity class |
| `PrefabsEditable/Auto/AI/Waypoints/E_AIWaypoint_Defend.et` | `SCR_DefendWaypoint` | — | AI entity class |
| `PrefabsEditable/Auto/AI/Waypoints/E_AIWaypoint_DefendSmall.et` | `SCR_DefendWaypoint` | — | AI entity class |
| `PrefabsEditable/Auto/AI/Waypoints/E_AIWaypoint_ForcedMove.et` | `SCR_AIWaypoint` | — | AI entity class |
| `PrefabsEditable/Auto/AI/Waypoints/E_AIWaypoint_GetIn.et` | `SCR_BoardingEntityWaypoint` | — | AI entity class |
| `PrefabsEditable/Auto/AI/Waypoints/E_AIWaypoint_GetInNearest.et` | `SCR_BoardingTimedWaypoint` | — | AI entity class |
| `PrefabsEditable/Auto/AI/Waypoints/E_AIWaypoint_GetInSelected.et` | `SCR_BoardingEntityWaypoint` | — | AI entity class |
| `PrefabsEditable/Auto/AI/Waypoints/E_AIWaypoint_GetOut.et` | `SCR_BoardingWaypoint` | — | AI entity class |
| `PrefabsEditable/Auto/AI/Waypoints/E_AIWaypoint_LoadSupplies.et` | `SCR_LoadSuppliesWaypoint` | — | AI entity class |
| `PrefabsEditable/Auto/AI/Waypoints/E_AIWaypoint_Move.et` | `SCR_AIWaypoint` | — | AI entity class |
| `PrefabsEditable/Auto/AI/Waypoints/E_AIWaypoint_Patrol.et` | `SCR_AIWaypoint` | — | AI entity class |
| `PrefabsEditable/Auto/AI/Waypoints/E_AIWaypoint_Scout.et` | `SCR_TimedWaypoint` | — | AI entity class |
| `PrefabsEditable/Auto/AI/Waypoints/E_AIWaypoint_SearchAndDestroy.et` | `SCR_SearchAndDestroyWaypoint` | — | AI entity class |
| `PrefabsEditable/Auto/AI/Waypoints/E_AIWaypoint_Suppress_Editor.et` | `SCR_SuppressWaypoint` | — | AI entity class |
| `PrefabsEditable/Auto/AI/Waypoints/E_AIWaypoint_UnflipVehicle_Editor.et` | `SCR_EntityWaypoint` | — | AI entity class |
| `PrefabsEditable/Auto/AI/Waypoints/E_AIWaypoint_UnloadSupplies.et` | `SCR_UnloadSuppliesWaypoint` | — | AI entity class |
| `PrefabsEditable/Auto/AI/Waypoints/E_AIWaypoint_Wait.et` | `SCR_TimedWaypoint` | — | AI entity class |
