# Vanilla AI Script and Class Catalog

Every path is relative to the official extracted game root.

## AI integration

| Script | Classes | Methods | Fields |
|---|---|---:|---:|
| `scripts/Game/AI/AIAutotest.c` | `AIAutotest`, `AIAutotestClass` | 8 | 21 |
| `scripts/Game/AI/BtVariables.c` | `BtVariableBool`, `BtVariableEntity`, `BtVariableInteger`, `BtVariableObject`, `BtVariableResourceName`, `BtVariableScalar`, `BtVariableString`, `BtVariableTypename`, `BtVariableVector` | 0 | 9 |
| `scripts/Game/AI/Components/SCR_AIBaseUtilityComponent.c` | `SCR_AIBaseUtilityComponent`, `SCR_AIBaseUtilityComponentClass` | 7 | 3 |
| `scripts/Game/AI/Components/SCR_AICharacterSettingsComponent.c` | `SCR_AICharacterSettingsComponent`, `SCR_AICharacterSettingsComponentClass` | 5 | 1 |
| `scripts/Game/AI/Components/SCR_AICombatComponent.c` | `SCR_AICombatComponent`, `SCR_AICombatComponentClass` | 68 | 61 |
| `scripts/Game/AI/Components/SCR_AIConfigComponent.c` | `SCR_AIConfigComponent`, `SCR_AIConfigComponentClass` | 11 | 28 |
| `scripts/Game/AI/Components/SCR_AIGroupCohesionComponent.c` | `SCR_AIGroupCohesionComponent`, `SCR_AIGroupCohesionComponentClass` | 12 | 9 |
| `scripts/Game/AI/Components/SCR_AIGroupInfoComponent.c` | `SCR_AIGroupInfoComponent`, `SCR_AIGroupInfoComponentClass` | 14 | 8 |
| `scripts/Game/AI/Components/SCR_AIGroupMovementComponent.c` | `SCR_AIGroupMovementComponent`, `SCR_AIGroupMovementComponentClass` | 1 | 0 |
| `scripts/Game/AI/Components/SCR_AIGroupSettingsComponent.c` | `SCR_AIGroupSettingsComponent`, `SCR_AIGroupSettingsComponentClass` | 8 | 2 |
| `scripts/Game/AI/Components/SCR_AIGroupUtilityComponent.c` | `SCR_AIGroupUtilityComponent`, `SCR_AIGroupUtilityComponentClass` | 48 | 33 |
| `scripts/Game/AI/Components/SCR_AIInfoBaseComponent.c` | `SCR_AIInfoBaseComponent`, `SCR_AIInfoBaseComponentClass` | 4 | 1 |
| `scripts/Game/AI/Components/SCR_AIInfoComponent.c` | `SCR_AIInfoComponent`, `SCR_AIInfoComponentClass` | 30 | 19 |
| `scripts/Game/AI/Components/SCR_AIMovementDetector.c` | `SCR_AIMovementDetector` | 3 | 10 |
| `scripts/Game/AI/Components/SCR_AISectorThreatFilter.c` | `SCR_AISectorThreatFilter`, `SCR_AIThreatSector` | 22 | 20 |
| `scripts/Game/AI/Components/SCR_AISettingsBaseComponent.c` | `SCR_AISettingsBaseComponent`, `SCR_AISettingsBaseComponentClass` | 13 | 1 |
| `scripts/Game/AI/Components/SCR_AISettingsComponent.c` | `SCR_AISettingsComponent`, `SCR_AISettingsComponentClass` | 4 | 17 |
| `scripts/Game/AI/Components/SCR_AISmartActionComponent.c` | `SCR_AISmartActionComponent`, `SCR_AISmartActionComponentClass` | 9 | 1 |
| `scripts/Game/AI/Components/SCR_AISmartActionSentinelComponent.c` | `SCR_AISmartActionSentinelComponent`, `SCR_AISmartActionSentinelComponentClass` | 15 | 14 |
| `scripts/Game/AI/Components/SCR_AIStaticArtilleryVehicleUsageComponent.c` | `SCR_AIStaticArtilleryVehicleUsageComponent`, `SCR_AIStaticArtilleryVehicleUsageComponentClass` | 2 | 4 |
| `scripts/Game/AI/Components/SCR_AIThreatSystem.c` | `SCR_AIThreatSystem` | 22 | 18 |
| `scripts/Game/AI/Components/SCR_AIUtilityComponent.c` | `SCR_AIUtilityComponent`, `SCR_AIUtilityComponentClass` | 20 | 24 |
| `scripts/Game/AI/Components/SCR_AIVehicleUsageComponent.c` | `SCR_AIVehicleUsageComponent`, `SCR_AIVehicleUsageComponentClass` | 18 | 13 |
| `scripts/Game/AI/Components/SCR_CharacterPerceivableComponent.c` | `SCR_CharacterPerceivableComponent`, `SCR_CharacterPerceivableComponentClass` | 2 | 1 |
| `scripts/Game/AI/Components/SCR_MailboxComponent.c` | `SCR_MailboxComponent`, `SCR_MailboxComponentClass` | 8 | 1 |
| `scripts/Game/AI/Components/SCR_VehiclePerceivableComponent.c` | `SCR_VehiclePerceivableComponent`, `SCR_VehiclePerceivableComponentClass` | 3 | 1 |
| `scripts/Game/AI/Configs/SCR_AIWeaponTypeHandlingConfig.c` | `SCR_AIWeaponTypeHandlingConfig` | 0 | 5 |
| `scripts/Game/AI/Configs/SCR_AIWeaponTypeSelectionConfig.c` | `SCR_AIWeaponTypeSelectionConfig` | 0 | 3 |
| `scripts/Game/AI/Events/Danger/SCR_AIDangerEvent_UnsafeArea.c` | `SCR_AIDangerEvent_UnsafeArea` | 2 | 3 |
| `scripts/Game/AI/SCR_AIAgentDebugPanel.c` | `SCR_AIAgentDebugPanel` | 14 | 10 |
| `scripts/Game/AI/SCR_AIDebug.c` | `SCR_AIDebug` | 5 | 1 |
| `scripts/Game/AI/SCR_AIDebugMessage.c` | `SCR_AIDebugMessage` | 2 | 7 |
| `scripts/Game/AI/SCR_AIDebugVisualization.c` | `SCR_AIDebugVisualization`, `SCR_AIDebugVisualizationClass` | 9 | 2 |
| `scripts/Game/AI/SCR_AISendMessageDebugUI.c` | `SCR_AISendMessageDebugUI`, `SCR_AISendMessageDebugUIClass` | 8 | 0 |
| `scripts/Game/AI/SCR_AIWorld.c` | `SCR_AIWorld`, `SCR_AIWorldClass` | 16 | 9 |
| `scripts/Game/AI/SCR_BirdAgent.c` | `SCR_Bird`, `SCR_BirdClass` | 6 | 3 |
| `scripts/Game/AI/SCR_ChimeraAIAgent.c` | `SCR_ChimeraAIAgent`, `SCR_ChimeraAIAgentClass` | 11 | 6 |
| `scripts/Game/AI/SCR_PlayerAIAgent.c` | `SCR_PlayerAIAgent`, `SCR_PlayerAIAgentClass` | 0 | 0 |
| `scripts/Game/AI/ScriptGenerator/SCR_AIScriptGeneratorConfig.c` | `SCR_AIScriptGeneratorConfig` | 0 | 4 |
| `scripts/Game/AI/ScriptGenerator/SCR_AISendGoalMessageGenerated.c` | `SCR_AISendGoalMessageGenerated` | 3 | 0 |
| `scripts/Game/AI/ScriptGenerator/SCR_AISendMessageGenerated.c` | `SCR_AISendMessageGenerated` | 6 | 1 |
| `scripts/Game/AI/ScriptGenerator/SCR_AISendOrderGenerated.c` | `SCR_AISendOrderGenerated` | 2 | 1 |
| `scripts/Game/AI/Tutorial/ScriptedPerceptionComponent.c` | `ScriptedPerceptionComponent`, `ScriptedPerceptionComponentClass` | 0 | 1 |
| `scripts/Game/AI/UserActions/SCR_LoiterUserAction.c` | `SCR_LoiterUserAction` | 12 | 4 |
| `scripts/Game/AI/UserActions/SCR_UserActionWithOccupancy.c` | `SCR_UserActionWithOccupancy` | 10 | 3 |
| `scripts/Game/AI/Utils/NodeError.c` | `SCR_AIErrorMessages` | 7 | 0 |
| `scripts/Game/AI/Utils/SCR_AISuppressionVolume.c` | `SCR_AISuppressionObjectVolumeBox`, `SCR_AISuppressionVolumeBase`, `SCR_AISuppressionVolumeBaseTargetBox`, `SCR_AISuppressionVolumeBox`, `SCR_AISuppressionVolumeClusterBox`, `SCR_AISuppressionVolumeSphere`, `SCR_AISuppressionVolumeWaypoint` | 30 | 12 |
| `scripts/Game/AI/Utils/SCR_AIUtils.c` | `SCR_AICompartmentHandling`, `SCR_AIDamageHandling`, `SCR_AIFactionHandling`, `SCR_AIIntegerOperations`, `SCR_AIMessageHandling`, `SCR_AINodePortsHelpers`, `SCR_AISmartActionHandling`, `SCR_AIStanceHandling`, `SCR_AIUtils`, `SCR_AIVehicleUsability`, `SCR_AIWeaponHandling`, `SCR_AIWorldHandling` | 37 | 0 |
| `scripts/Game/AI/Utils/SCR_BTParam.c` | `SCR_BTParam`, `SCR_BTParamAssignable`, `SCR_BTParamBase`, `SCR_BTParamRef` | 15 | 6 |
| `scripts/Game/Character/Commands/SCR_LoiterCustomAnimData.c` | `SCR_LoiterCustomAnimData` | 18 | 3 |
| `scripts/Game/Commanding/Commands/SCR_RecruitAIGroupCommand.c` | `SCR_RecruitAIGroupCommand` | 3 | 0 |
| `scripts/Game/Commanding/Commands/SCR_RemoveAIGroupCommand.c` | `SCR_RemoveAIGroupCommand` | 2 | 0 |
| `scripts/Game/Components/Spawner/CatalogSpawner/SCR_SpawnerAIGroupManager.c` | `SCR_SpawnerAIGroupManagerComponent`, `SCR_SpawnerAIGroupManagerComponentClass` | 5 | 8 |
| `scripts/Game/DataCollection/AnalyticsDataCollectionModules/SCR_AnalyticsDataCollectionAiGroupCostModule.c` | `SCR_AnalyticsDataCollectionAiGroupCostModule` | 4 | 0 |
| `scripts/Game/Editor/Containers/Attributes/SCR_AIFormationEditorAttribute.c` | `SCR_AIFormationEditorAttribute` | 2 | 0 |
| `scripts/Game/Editor/Containers/Attributes/SCR_AIGroupCombatModeAttribute.c` | `SCR_AIGroupCombatModeAttribute` | 2 | 0 |
| `scripts/Game/Editor/Containers/Attributes/SCR_AIGroupFactionEditorAttribute.c` | `SCR_AIGroupFactionEditorAttribute` | 3 | 0 |
| `scripts/Game/Editor/Containers/Attributes/SCR_AIMovementSpeedEditorAttribute.c` | `SCR_AiMovementSpeedEditorAttribute` | 2 | 0 |
| `scripts/Game/Editor/Containers/Attributes/SCR_AISkillEditorAttribute.c` | `SCR_AiSkillEditorAttribute` | 2 | 0 |
| `scripts/Game/Editor/Containers/Attributes/SCR_AIStanceEditorAttribute.c` | `SCR_AiStanceEditorAttribute` | 2 | 0 |
| `scripts/Game/Editor/Containers/Attributes/SCR_AIWaypointArtillerySupportAmmoTypeAttribute.c` | `SCR_AIWaypointArtillerySupportAmmoTypeAttribute` | 2 | 0 |
| `scripts/Game/Editor/Containers/Attributes/SCR_AIWaypointArtillerySupportShotCountAttribute.c` | `SCR_AIWaypointArtillerySupportShotCountAttribute` | 2 | 0 |
| `scripts/Game/Editor/Containers/UIInfo/SCR_AIGroupUIInfo.c` | `SCR_AIGroupUIInfo` | 4 | 4 |
| `scripts/Game/Editor/UI/Components/Tooltips/Tooltips/Details/SCR_AIStateTooltipDetail.c` | `SCR_AIStateTooltipDetail` | 3 | 7 |
| `scripts/Game/Effects/ParticleEmitter/VehicleBody/BTRBodyDustTrail.c` | `BTRBodyDustTrail`, `BTRBodyDustTrailClass` | 2 | 0 |
| `scripts/Game/Entities/SCR_AIGroup.c` | `SCR_AIGroup`, `SCR_AIGroupClass` | 232 | 99 |
| `scripts/Game/Entities/SCR_AirstrikePrototype.c` | `SCR_AirstrikePrototype`, `SCR_AirstrikePrototypeClass` | 11 | 20 |
| `scripts/Game/GameMode/Statistics/SCR_GameModeStatistics.c` | `SCR_AILODRecord` | 54 | 45 |
| `scripts/Game/generated/Character/CharacterHeadAimingComponent.c` | `CharacterHeadAimingComponent`, `CharacterHeadAimingComponentClass` | 7 | 0 |
| `scripts/Game/generated/Components/AIAnimalManagerComponent.c` | `AIAnimalManagerComponent`, `AIAnimalManagerComponentClass` | 1 | 0 |
| `scripts/Game/generated/Components/AIBirdManagerComponent.c` | `AIBirdManagerComponent`, `AIBirdManagerComponentClass` | 0 | 0 |
| `scripts/Game/generated/Components/AimingComponent.c` | `AimingComponent` | 13 | 0 |
| `scripts/Game/generated/Components/AimingComponentClass.c` | `AimingComponentClass` | 0 | 0 |
| `scripts/Game/generated/Components/CharacterAimingComponent.c` | `CharacterAimingComponent` | 0 | 0 |
| `scripts/Game/generated/Components/CharacterAimingComponentClass.c` | `CharacterAimingComponentClass` | 0 | 0 |
| `scripts/Game/generated/Components/PerceptionComponent.c` | `PerceptionComponent`, `PerceptionComponentClass` | 11 | 0 |
| `scripts/Game/generated/InventorySystem/AimingModifierAttributes.c` | `AimingModifierAttributes` | 0 | 0 |
| `scripts/Game/generated/Perception/PerceptionManager.c` | `PerceptionManager`, `PerceptionManagerClass` | 3 | 0 |
| `scripts/Game/generated/System/AIAmbientLightProbeSystem.c` | `AIAmbientLightProbeSystem` | 0 | 0 |
| `scripts/Game/generated/System/AIFlockUpdateSystem.c` | `AIFlockUpdateSystem` | 0 | 0 |
| `scripts/Game/generated/System/AIObstacleAvoidanceSystem.c` | `AIObstacleAvoidanceSystem` | 0 | 0 |
| `scripts/Game/generated/System/AISmartActionSystem.c` | `AISmartActionSystem` | 2 | 0 |
| `scripts/Game/generated/System/AIVehicleKnowledgeSystem.c` | `AIVehicleKnowledgeSystem` | 0 | 0 |
| `scripts/Game/generated/System/PerceptionSystem.c` | `PerceptionSystem` | 0 | 0 |
| `scripts/Game/generated/Systems/Persistence/Serializers/AICarMovementComponentSerializer.c` | `AICarMovementComponentSerializer` | 0 | 0 |
| `scripts/Game/generated/Systems/Persistence/Serializers/PerceptionComponentSerializer.c` | `PerceptionComponentSerializer` | 0 | 0 |
| `scripts/Game/generated/Turrets/TurretComponent.c` | `TurretComponent` | 13 | 0 |
| `scripts/Game/generated/Turrets/TurretComponentClass.c` | `TurretComponentClass` | 0 | 0 |
| `scripts/Game/generated/UI/HUD/SelectionMenu/AIMessageSelectionMenuEntry.c` | `AIMessageSelectionMenuEntry` | 3 | 0 |
| `scripts/Game/generated/Vehicle/AirplaneControllerComponent.c` | `AirplaneControllerComponent` | 1 | 0 |
| `scripts/Game/generated/Vehicle/AirplaneControllerComponentClass.c` | `AirplaneControllerComponentClass` | 0 | 0 |
| `scripts/Game/generated/WorldSystems/AICenterOfMassSystem.c` | `AICenterOfMassSystem` | 0 | 0 |
| `scripts/Game/generated/WorldSystems/BehaviorTreeSystem.c` | `BehaviorTreeSystem` | 0 | 0 |
| `scripts/Game/generated/WorldSystems/NavmeshSystem.c` | `NavmeshSystem` | 0 | 0 |
| `scripts/Game/Global/SCR_ControllerSettings.c` | `SCR_AimSensitivitySettings` | 3 | 25 |
| `scripts/Game/Plugins/Persistence/System/Serializers/Components/AI/AIControlComponentSerializer.c` | `AIControlComponentSerializer` | 4 | 0 |
| `scripts/Game/Plugins/Persistence/System/Serializers/Components/AI/AIFormationComponentSerializer.c` | `AIFormationComponentSerializer` | 3 | 0 |
| `scripts/Game/Plugins/Persistence/System/Serializers/Components/AI/SCR_AICombatComponentSerializer.c` | `SCR_AICombatComponentSerializer` | 3 | 0 |
| `scripts/Game/Plugins/Persistence/System/Serializers/Components/AI/SCR_AIGroupUtilityComponentSerializer.c` | `SCR_AIGroupUtilityComponentSerializer` | 3 | 0 |
| `scripts/Game/Plugins/Persistence/System/Serializers/Entities/AIWaypointCycleSerializer.c` | `AIWaypointCycleSerializer` | 10 | 5 |
| `scripts/Game/Plugins/Persistence/System/Serializers/Entities/SCR_AIGroupSerializer.c` | `SCR_AIGroupSerializer` | 28 | 6 |
| `scripts/Game/Plugins/Persistence/System/Serializers/Entities/SCR_AIWaypointArtillerySupportSerializer.c` | `SCR_AIWaypointArtillerySupportSerializer` | 3 | 0 |
| `scripts/Game/ScenarioFramework/Actions/SCR_ScenarioFrameworkAIActionSetRadioFrequency.c` | `SCR_ScenarioFrameworkAIActionSetRadioFrequency` | 2 | 2 |
| `scripts/Game/ScenarioFramework/Waypoints/SCR_ScenarioFrameworkWaypoint.c` | `SCR_ScenarioFrameworkWaypointSmartAction` | 32 | 7 |
| `scripts/Game/ScenarioFramework/Waypoints/SCR_ScenarioFrameworkWaypointCaptureRelay.c` | `SCR_ScenarioFrameworkWaypointCaptureRelay` | 10 | 10 |
| `scripts/Game/ScenarioFramework/Waypoints/SCR_ScenarioFrameworkWaypointObservationPost.c` | `SCR_ScenarioFrameworkWaypointObservationPost` | 10 | 10 |
| `scripts/Game/ScenarioFramework/Waypoints/SCR_ScenarioFrameworkWaypointOpenGate.c` | `SCR_ScenarioFrameworkWaypointOpenGate` | 10 | 10 |
| `scripts/Game/ScenarioFramework/Waypoints/SCR_ScenarioFrameworkWaypointUserAction.c` | `SCR_ScenarioFrameworkWaypointUserAction` | 10 | 10 |
| `scripts/Game/Systems/SCR_AIEnemyMarkingSystem.c` | `SCR_AIEnemyMarkingSystem` | 7 | 13 |
| `scripts/Game/Systems/SCR_AISmartActionSystem.c` | `SCR_AISmartActionSystem` | 3 | 0 |
| `scripts/Game/TaskSolver/GroupCondition/SCR_AIGroupAutonomyCheck.c` | `SCR_AIGroupAutonomyCheck` | 1 | 1 |
| `scripts/Game/TaskSolver/GroupCondition/SCR_AIGroupConditionCheck.c` | `SCR_AIGroupConditionCheck` | 2 | 2 |
| `scripts/Game/TaskSolver/GroupCondition/SCR_AIGroupConditionManager.c` | `SCR_AIGroupConditionManager` | 7 | 7 |
| `scripts/Game/TaskSolver/GroupCondition/SCR_AIGroupSubordinationCheck.c` | `SCR_AIGroupSubordinationCheck` | 1 | 0 |
| `scripts/Game/UI/Debug/SCR_AIDebugInfoComponent.c` | `SCR_AIDebugInfoComponent` | 3 | 15 |
| `scripts/Game/UI/Debug/SCR_AIMessageVisualization.c` | `SCR_AIMessageVisualization` | 2 | 5 |
| `scripts/Game/UI/HUD/SelectionMenu/Entries/SCR_AIMessageSelectionMenuEntry.c` | `SCR_AIMessageSelectionMenuEntry` | 6 | 2 |
| `scripts/GameLib/attributes.c` | `BTNodeAttribute`, `BTNodeInAttribute`, `BTNodeOutAttribute` | 3 | 4 |
| `scripts/WorkbenchGame/ResourceManager/SCR_ValidateBehaviorTreesPlugin.c` | `SCR_ValidateBehaviorTreesPlugin` | 1 | 0 |
| `scripts/WorkbenchGame/ScriptEditor/SCR_AiScriptGeneratorPlugin.c` | `SCR_AiScriptGenerator_Class`, `SCR_AiScriptGenerator_ClassGeneratorBase`, `SCR_AiScriptGenerator_OutputFormatBuffer`, `SCR_AiScriptGenerator_Parser`, `SCR_AiScriptGenerator_SendGoalMessageGenerator`, `SCR_AiScriptGenerator_SendInfoMessageGenerator`, `SCR_AiScriptGenerator_SendOrderGenerator`, `SCR_AiScriptGenerator_Variable`, `SCR_AiScriptGeneratorPlugin` | 34 | 23 |

## Aiming nodes

| Script | Classes | Methods | Fields |
|---|---|---:|---:|
| `scripts/Game/AI/ScriptedNodes/Aiming/SCR_AIGetAimCompensation.c` | `SCR_AIGetAimCompensation` | 11 | 17 |
| `scripts/Game/AI/ScriptedNodes/Aiming/SCR_AIGetAimDistanceCompensation.c` | `SCR_AIGetAimDistanceCompensation` | 2 | 1 |
| `scripts/Game/AI/ScriptedNodes/Aiming/SCR_AIGetAimErrorOffset.c` | `SCR_AIGetAimErrorOffset` | 14 | 6 |
| `scripts/Game/AI/ScriptedNodes/Aiming/SCR_AIGetFireTimes.c` | `SCR_AIGetFireTimes` | 3 | 11 |
| `scripts/Game/AI/ScriptedNodes/Aiming/SCR_AIGetSuppressionPosition.c` | `SCR_AIGetSuppressionPosition` | 6 | 3 |

## Behavior and activities

| Script | Classes | Methods | Fields |
|---|---|---:|---:|
| `scripts/Game/AI/Behavior/ActivityFeatures/SCR_AIActivityFeatureBase.c` | `SCR_AIActivityFeatureBase` | 1 | 0 |
| `scripts/Game/AI/Behavior/ActivityFeatures/SCR_AIActivityIllumFlareFeature.c` | `SCR_AIActivityIllumFlareFeature` | 2 | 0 |
| `scripts/Game/AI/Behavior/ActivityFeatures/SCR_AIActivitySmokeCoverFeature.c` | `SCR_AIActivitySmokeCoverFeature`, `SCR_AIActivitySmokeCoverFeatureAgent`, `SCR_AIActivitySmokeCoverFeatureCluster`, `SCR_AIHealActivitySmokeCoverFeature` | 15 | 6 |
| `scripts/Game/AI/Behavior/ClusterActivities/SCR_AIAttackClusterActivity.c` | `SCR_AIAttackClusterActivity` | 10 | 3 |
| `scripts/Game/AI/Behavior/ClusterActivities/SCR_AIClustersCompositeAction.c` | `SCR_AIClustersCompositeAction` | 0 | 0 |
| `scripts/Game/AI/Behavior/ClusterActivities/SCR_AIDefendFromClusterActivity.c` | `SCR_AIDefendFromClusterActivity` | 6 | 1 |
| `scripts/Game/AI/Behavior/ClusterActivities/SCR_AIFireteamsClusterActivity.c` | `SCR_AIFireteamsClusterActivity` | 2 | 1 |
| `scripts/Game/AI/Behavior/ClusterActivities/SCR_AIInvestigateClusterActivity.c` | `SCR_AIInvestigateClusterActivity` | 11 | 3 |
| `scripts/Game/AI/Behavior/DecoratorTestScripted.c` | `DecoratorTestNotNull` | 1 | 0 |
| `scripts/Game/AI/Behavior/SCR_AIAction.c` | `SCR_AIActionBase` | 18 | 8 |
| `scripts/Game/AI/Behavior/SCR_AIActivity.c` | `SCR_AIActivityBase`, `SCR_AIIdleActivity` | 9 | 4 |
| `scripts/Game/AI/Behavior/SCR_AIAnimateActivity.c` | `SCR_AIAnimateActivity` | 6 | 1 |
| `scripts/Game/AI/Behavior/SCR_AIAnimateBehavior.c` | `SCR_AIAnimateBehavior`, `SCR_AIGetAnimateBehaviorParameters` | 5 | 4 |
| `scripts/Game/AI/Behavior/SCR_AIAnimation_Base.c` | `SCR_AIAnimation_Base`, `SCR_AIAnimation_Loitering`, `SCR_AIAnimation_OfficerMission_Table`, `SCR_AIAnimation_OfficerMission_Walking`, `SCR_AIAnimation_Pushups`, `SCR_AIAnimation_Sitting`, `SCR_AILoiterAnimation_Base` | 17 | 2 |
| `scripts/Game/AI/Behavior/SCR_AIAnimation_Recovery.c` | `SCR_AIAnimation_Recovery`, `SCR_AIAnimation_Recovery_Pull`, `SCR_AIAnimation_Recovery_Push` | 3 | 0 |
| `scripts/Game/AI/Behavior/SCR_AIAttackBehavior.c` | `SCR_AIAttackBehavior` | 11 | 8 |
| `scripts/Game/AI/Behavior/SCR_AIAvoidCharacterBehavior.c` | `SCR_AIAvoidCharacterBehavior` | 7 | 2 |
| `scripts/Game/AI/Behavior/SCR_AIBehavior.c` | `SCR_AIBehaviorBase`, `SCR_AIIdleBehavior`, `SCR_AIWaitBehavior` | 11 | 5 |
| `scripts/Game/AI/Behavior/SCR_AICompositeActionParallel.c` | `SCR_AICompositeActionParallel` | 6 | 1 |
| `scripts/Game/AI/Behavior/SCR_AIDefendActivity.c` | `SCR_AIDefendActivity` | 12 | 2 |
| `scripts/Game/AI/Behavior/SCR_AIDefendBehavior.c` | `SCR_AIDefendBehavior` | 4 | 3 |
| `scripts/Game/AI/Behavior/SCR_AIFindFirePositionBehavior.c` | `SCR_AIFindFirePositionBehavior`, `SCR_AIGetFindFirePositionNextPos`, `SCR_AIGetFirePositionBehaviorParameters` | 6 | 5 |
| `scripts/Game/AI/Behavior/SCR_AIFireIllumFlareBehavior.c` | `SCR_AIFireIllumFlareBehavior` | 7 | 5 |
| `scripts/Game/AI/Behavior/SCR_AIFireteamsActivity.c` | `SCR_AIFireteamsActivity` | 10 | 1 |
| `scripts/Game/AI/Behavior/SCR_AIFollowActivity.c` | `SCR_AIFollowActivity` | 8 | 4 |
| `scripts/Game/AI/Behavior/SCR_AIGetInActivity.c` | `SCR_AIGetInActivity` | 8 | 4 |
| `scripts/Game/AI/Behavior/SCR_AIGetOutActivity.c` | `SCR_AIGetOutActivity` | 4 | 2 |
| `scripts/Game/AI/Behavior/SCR_AIHealActivity.c` | `SCR_AIGetHealActivityParameters`, `SCR_AIHealActivity`, `SCR_AISetHealActivityParameters` | 6 | 5 |
| `scripts/Game/AI/Behavior/SCR_AIHealingBehavior.c` | `SCR_AIHealBehavior` | 5 | 5 |
| `scripts/Game/AI/Behavior/SCR_AIHealWaitBehavior.c` | `SCR_AIHealWaitBehavior` | 4 | 1 |
| `scripts/Game/AI/Behavior/SCR_AIIdleBehavior_Driver.c` | `SCR_AIIdleBehavior_Driver` | 13 | 5 |
| `scripts/Game/AI/Behavior/SCR_AILookAction.c` | `SCR_AILookAction` | 7 | 6 |
| `scripts/Game/AI/Behavior/SCR_AILookAtThreatSystemLogic.c` | `SCR_AILookAtThreatSystemLogic` | 8 | 14 |
| `scripts/Game/AI/Behavior/SCR_AIMedicHealBehavior.c` | `SCR_AIMedicHealBehavior` | 5 | 3 |
| `scripts/Game/AI/Behavior/SCR_AIMoveActivity.c` | `SCR_AIMoveActivity` | 8 | 4 |
| `scripts/Game/AI/Behavior/SCR_AIMoveBehavior.c` | `SCR_AIMoveAndInvestigateBehavior`, `SCR_AIMoveBehaviorBase`, `SCR_AIMoveIndividuallyBehavior`, `SCR_AIMoveInFormationBehavior`, `SCR_AISetInvestigateBehaviorParameters` | 8 | 12 |
| `scripts/Game/AI/Behavior/SCR_AIMoveFromDanger.c` | `SCR_AIGetPilotMoveFromIncomingVehicleBehaviorParameters`, `SCR_AIMoveFromDangerBehavior`, `SCR_AIMoveFromGrenadeBehavior`, `SCR_AIMoveFromIncomingVehicleBehavior`, `SCR_AIMoveFromUnsafeAreaBehavior`, `SCR_AIMoveFromVehicleHornBehavior`, `SCR_AIPilotMoveFromIncomingVehicleBehavior` | 17 | 9 |
| `scripts/Game/AI/Behavior/SCR_AIObserveThreatSystemBehavior.c` | `SCR_AIObserveThreatSystemBehavior` | 15 | 8 |
| `scripts/Game/AI/Behavior/SCR_AIObserveUnknownFireBehavior.c` | `SCR_AIGetObserveUnknownFireBehaviorParameters`, `SCR_AIObserveUnknownFireBehavior`, `SCR_AISetObserveUnknownFireBehaviorParameters` | 9 | 11 |
| `scripts/Game/AI/Behavior/SCR_AIPerformActionActivity.c` | `SCR_AIPerformActionActivity` | 2 | 1 |
| `scripts/Game/AI/Behavior/SCR_AIPerformActionBehavior.c` | `SCR_AIPerformActionBehavior` | 4 | 1 |
| `scripts/Game/AI/Behavior/SCR_AIPickupInventoryItemsBehavior.c` | `SCR_AIGetPickupInventoryItemsParameters`, `SCR_AIPickupInventoryItemsBehavior` | 4 | 3 |
| `scripts/Game/AI/Behavior/SCR_AIProvideAmmoBehavior.c` | `SCR_AIGetProvideAmmoBehaviorParameters`, `SCR_AIProvideAmmoBehavior` | 5 | 3 |
| `scripts/Game/AI/Behavior/SCR_AIResupplyActivity.c` | `SCR_AIResupplyActivity` | 3 | 2 |
| `scripts/Game/AI/Behavior/SCR_AIRetreatBehavior.c` | `SCR_AIGetRetreatFromTargetBehaviorParameters`, `SCR_AIRetreatFromTargetBehavior`, `SCR_AIRetreatWhileLookAtBehavior` | 8 | 6 |
| `scripts/Game/AI/Behavior/SCR_AIScenarioFrameworkPriorityAction.c` | `SCR_AIScenarioFrameworkDummyPriorityAction` | 0 | 0 |
| `scripts/Game/AI/Behavior/SCR_AISearchAndDestroyActivity.c` | `SCR_AISearchAndDestroyActivity` | 15 | 16 |
| `scripts/Game/AI/Behavior/SCR_AIStaticArtilleryActivity.c` | `SCR_AIStaticArtilleryActivity` | 10 | 6 |
| `scripts/Game/AI/Behavior/SCR_AIStaticArtilleryBehavior.c` | `SCR_AIGetStaticArtilleryBehaviorParameters`, `SCR_AISetStaticArtilleryBehaviorParameters`, `SCR_AIStaticArtilleryBehavior`, `SCR_AIStaticArtilleryBehavior_ShootingLogic` | 13 | 11 |
| `scripts/Game/AI/Behavior/SCR_AISuppressActivity.c` | `SCR_AISuppressActivity` | 4 | 1 |
| `scripts/Game/AI/Behavior/SCR_AISuppressBehavior.c` | `SCR_AISuppressBehavior`, `SCR_AISuppressGroupClusterBehavior` | 11 | 16 |
| `scripts/Game/AI/Behavior/SCR_AITargetInfo.c` | `SCR_AITargetInfo` | 5 | 8 |
| `scripts/Game/AI/Behavior/SCR_AIThrowGrenadeToBehavior.c` | `SCR_AIThrowGrenadeToBehavior` | 9 | 5 |
| `scripts/Game/AI/Behavior/SCR_AIUnflipVehicleActivity.c` | `SCR_AIUnflipVehicleActivity` | 5 | 4 |
| `scripts/Game/AI/Behavior/SCR_AIVehicleBehavior.c` | `SCR_AIGetInVehicle`, `SCR_AIGetOutVehicle`, `SCR_AIUnflipVehicle`, `SCR_AIVehicleBehavior` | 12 | 6 |
| `scripts/Game/AI/Behavior/SCR_AIVehicleCombatActivity.c` | `SCR_AIVehicleCombatActivity` | 11 | 0 |
| `scripts/Game/AI/Behavior/SCR_CustomAnimData_Base.c` | `SCR_CustomAnimData_Properties`, `SCR_CustomAnimDataConfig_Base` | 1 | 16 |
| `scripts/Game/AI/Behavior/SCR_SmartActionWaypoint.c` | `SCR_SmartActionWaypoint`, `SCR_SmartActionWaypointClass` | 2 | 3 |

## Communication

| Script | Classes | Methods | Fields |
|---|---|---:|---:|
| `scripts/Game/AI/Talk/SCR_AICommsHandler.c` | `SCR_AICommsHandler` | 22 | 13 |
| `scripts/Game/AI/Talk/SCR_AISoundHandling.c` | `SCR_AISoundHandling` | 20 | 0 |
| `scripts/Game/AI/Talk/SCR_AITalkRequest.c` | `SCR_AITalkRequest` | 3 | 11 |

## Cover system

| Script | Classes | Methods | Fields |
|---|---|---:|---:|
| `scripts/Game/AI/Covers/SCR_AICoverLock.c` | `SCR_AICoverLock` | 6 | 7 |
| `scripts/Game/AI/Covers/SCR_AIFindCover.c` | `SCR_AIFindCover` | 6 | 7 |
| `scripts/Game/AI/Covers/SCR_AIGetCoverParameters.c` | `SCR_AIGetCoverParameters` | 2 | 0 |

## Engine API

| Script | Classes | Methods | Fields |
|---|---|---:|---:|
| `scripts/Game/generated/AI/AIActionBase.c` | `AIActionBase` | 22 | 0 |
| `scripts/Game/generated/AI/AIAgent.c` | `AIAgent`, `AIAgentClass` | 23 | 0 |
| `scripts/Game/generated/AI/AIAnimal.c` | `AIAnimal`, `AIAnimalClass` | 4 | 0 |
| `scripts/Game/generated/AI/AIAnimalManagerReactToCloseEntitiesMovement.c` | `AIAnimalManagerReactToCloseEntitiesMovement` | 0 | 0 |
| `scripts/Game/generated/AI/AIAnimalReactToDanger.c` | `AIAnimalReactToDanger` | 0 | 0 |
| `scripts/Game/generated/AI/AIBaseAimingComponent.c` | `AIBaseAimingComponent`, `AIBaseAimingComponentClass` | 0 | 0 |
| `scripts/Game/generated/AI/AIBaseMovementComponent.c` | `AIBaseMovementComponent`, `AIBaseMovementComponentClass` | 5 | 0 |
| `scripts/Game/generated/AI/AIBaseUtilityComponent.c` | `AIBaseUtilityComponent`, `AIBaseUtilityComponentClass` | 22 | 0 |
| `scripts/Game/generated/AI/AIBehaviorTreeComponent.c` | `AIBehaviorTreeComponent`, `AIBehaviorTreeComponentClass` | 1 | 0 |
| `scripts/Game/generated/AI/AIBehaviorTreeComponentBase.c` | `AIBehaviorTreeComponentBase`, `AIBehaviorTreeComponentBaseClass` | 0 | 0 |
| `scripts/Game/generated/AI/AICarMovementComponent.c` | `AICarMovementComponent` | 3 | 0 |
| `scripts/Game/generated/AI/AICarMovementComponentClass.c` | `AICarMovementComponentClass` | 0 | 0 |
| `scripts/Game/generated/AI/AIChimeraBehaviorTreeComponent.c` | `AIChimeraBehaviorTreeComponent`, `AIChimeraBehaviorTreeComponentClass` | 1 | 0 |
| `scripts/Game/generated/AI/AICombatPropertiesComponent.c` | `AICombatPropertiesComponent` | 0 | 0 |
| `scripts/Game/generated/AI/AICombatPropertiesComponentClass.c` | `AICombatPropertiesComponentClass` | 0 | 0 |
| `scripts/Game/generated/AI/AICommunicationComponent.c` | `AICommunicationComponent`, `AICommunicationComponentClass` | 13 | 0 |
| `scripts/Game/generated/AI/AIComponent.c` | `AIComponent` | 1 | 0 |
| `scripts/Game/generated/AI/AIComponentClass.c` | `AIComponentClass` | 0 | 0 |
| `scripts/Game/generated/AI/AIComponentEntity.c` | `AIComponentEntity`, `AIComponentEntityClass` | 0 | 0 |
| `scripts/Game/generated/AI/AIControlComponent.c` | `AIControlComponent`, `AIControlComponentClass` | 4 | 0 |
| `scripts/Game/generated/AI/AIDangerEvent.c` | `AIDangerEvent` | 4 | 0 |
| `scripts/Game/generated/AI/AIDangerEventWeaponFire.c` | `AIDangerEventWeaponFire` | 5 | 0 |
| `scripts/Game/generated/AI/AIDiagSystem.c` | `AIDiagSystem` | 0 | 0 |
| `scripts/Game/generated/AI/AIEvent.c` | `AIEvent` | 7 | 0 |
| `scripts/Game/generated/AI/AIExtraMoveParams.c` | `AIExtraMoveParams` | 2 | 0 |
| `scripts/Game/generated/AI/AIFlock.c` | `AIFlock`, `AIFlockClass` | 7 | 0 |
| `scripts/Game/generated/AI/AIFlyingMovementComponent.c` | `AIFlyingMovementComponent`, `AIFlyingMovementComponentClass` | 0 | 0 |
| `scripts/Game/generated/AI/AIFormationComponent.c` | `AIFormationComponent` | 4 | 0 |
| `scripts/Game/generated/AI/AIFormationComponentClass.c` | `AIFormationComponentClass` | 0 | 0 |
| `scripts/Game/generated/AI/AIFormationDefinition.c` | `AIFormationDefinition` | 5 | 0 |
| `scripts/Game/generated/AI/AIGroup.c` | `AIGroup`, `AIGroupClass` | 27 | 0 |
| `scripts/Game/generated/AI/AIGroupMovementComponent.c` | `AIGroupMovementComponent`, `AIGroupMovementComponentClass` | 18 | 0 |
| `scripts/Game/generated/AI/AIHelicopterMovementComponent.c` | `AIHelicopterMovementComponent`, `AIHelicopterMovementComponentClass` | 0 | 0 |
| `scripts/Game/generated/AI/AIMessage.c` | `AIMessage` | 14 | 0 |
| `scripts/Game/generated/AI/AimPoint.c` | `AimPoint` | 1 | 0 |
| `scripts/Game/generated/AI/AIOnMessage.c` | `AIOnMessage` | 0 | 0 |
| `scripts/Game/generated/AI/AIOrder.c` | `AIOrder` | 4 | 0 |
| `scripts/Game/generated/AI/AIPathfindingComponent.c` | `AIPathfindingComponent`, `AIPathfindingComponentClass` | 4 | 0 |
| `scripts/Game/generated/AI/AISmartActionUserComponent.c` | `AISmartActionUserComponent` | 0 | 0 |
| `scripts/Game/generated/AI/AISmartActionUserComponentClass.c` | `AISmartActionUserComponentClass` | 0 | 0 |
| `scripts/Game/generated/AI/AISpawnerGroup.c` | `AISpawnerGroup`, `AISpawnerGroupClass` | 5 | 0 |
| `scripts/Game/generated/AI/AITask.c` | `AITask` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskAim.c` | `AITaskAim` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskCallMethod.c` | `AITaskCallMethod` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskChangeStance.c` | `AITaskChangeStance` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskCharacterAim.c` | `AITaskCharacterAim` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskCharacterRaiseWeapon.c` | `AITaskCharacterRaiseWeapon` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskCharacterSetMovementSpeed.c` | `AITaskCharacterSetMovementSpeed` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskCharacterStop.c` | `AITaskCharacterStop` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskClearDanger.c` | `AITaskClearDanger` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskCreateGroup.c` | `AITaskCreateGroup` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskCreatePosition.c` | `AITaskCreatePosition` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskCurrentOrder.c` | `AITaskCurrentOrder` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskFindEntity.c` | `AITaskFindEntity` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskFindSmartAction.c` | `AITaskFindSmartAction` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskFinishOrder.c` | `AITaskFinishOrder` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskFire.c` | `AITaskFire` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskGetAimingPosition.c` | `AITaskGetAimingPosition` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskGetControlledEntity.c` | `AITaskGetControlledEntity` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskGetCurrentSmartAction.c` | `AITaskGetCurrentSmartAction` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskGetFormationOffset.c` | `AITaskGetFormationOffset` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskGetGroupChildren.c` | `AITaskGetGroupChildren` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskGetInVehicle.c` | `AITaskGetInVehicle` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskGetOutVehicle.c` | `AITaskGetOutVehicle` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskGetSmartActionParams.c` | `AITaskGetSmartActionParams` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskGetWaypoint.c` | `AITaskGetWaypoint` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskGroupMove.c` | `AITaskGroupMove` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskGroupMoveToEntity.c` | `AITaskGroupMoveToEntity` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskGroupSetMovementSpeed.c` | `AITaskGroupSetMovementSpeed` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskIdle.c` | `AITaskIdle` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskMove.c` | `AITaskMove` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskMoveInFormation.c` | `AITaskMoveInFormation` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskMoveToEntity.c` | `AITaskMoveToEntity` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskMoveToWaypoint.c` | `AITaskMoveToWaypoint` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskOrient.c` | `AITaskOrient` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskPerformObjectAction.c` | `AITaskPerformObjectAction` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskPerformSmartAction.c` | `AITaskPerformSmartAction` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskPickTarget.c` | `AITaskPickTarget` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskPlayGesture.c` | `AITaskPlayGesture` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskReload.c` | `AITaskReload` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskRequestAction.c` | `AITaskRequestAction` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskResetPathfindingFilters.c` | `AITaskResetPathfindingFilters` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskReturnState.c` | `AITaskReturnState` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskScripted.c` | `AITaskScripted` | 4 | 0 |
| `scripts/Game/generated/AI/AITaskSendOrder.c` | `AITaskSendOrder` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskSetADS.c` | `AITaskSetADS` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskSetMovementSpeed.c` | `AITaskSetMovementSpeed` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskSetPathfindingFilters.c` | `AITaskSetPathfindingFilters` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskSetVariable.c` | `AITaskSetVariable` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskStop.c` | `AITaskStop` | 0 | 0 |
| `scripts/Game/generated/AI/AITaskThrowGrenade.c` | `AITaskThrowGrenade` | 0 | 0 |
| `scripts/Game/generated/AI/AITurretAimingComponent.c` | `AITurretAimingComponent`, `AITurretAimingComponentClass` | 0 | 0 |
| `scripts/Game/generated/AI/AIWaypoint.c` | `AIWaypoint`, `AIWaypointClass` | 7 | 0 |
| `scripts/Game/generated/AI/AIWaypointCycle.c` | `AIWaypointCycle`, `AIWaypointCycleClass` | 5 | 0 |
| `scripts/Game/generated/AI/AIWeaponTargetSelector.c` | `AIWeaponTargetSelector` | 17 | 0 |
| `scripts/Game/generated/AI/AIWorld.c` | `AIWorld`, `AIWorldClass` | 16 | 0 |
| `scripts/Game/generated/AI/AIWorldSystem.c` | `AIWorldSystem` | 1 | 0 |
| `scripts/Game/generated/AI/Animals/AIFlockMovementComponent.c` | `AIFlockMovementComponent`, `AIFlockMovementComponentClass` | 0 | 0 |
| `scripts/Game/generated/AI/AssignmentSolver.c` | `AssignmentSolver` | 2 | 0 |
| `scripts/Game/generated/AI/BaseAimPoint.c` | `BaseAimPoint` | 2 | 0 |
| `scripts/Game/generated/AI/BaseDecoratorTest.c` | `BaseDecoratorTest` | 0 | 0 |
| `scripts/Game/generated/AI/BaseSinglePortContainer.c` | `BaseSinglePortContainer` | 0 | 0 |
| `scripts/Game/generated/AI/BehaviorTree.c` | `BehaviorTree` | 0 | 0 |
| `scripts/Game/generated/AI/BtVariable.c` | `BtVariable` | 1 | 0 |
| `scripts/Game/generated/AI/Character/AICharacterAimingComponent.c` | `AICharacterAimingComponent`, `AICharacterAimingComponentClass` | 0 | 0 |
| `scripts/Game/generated/AI/Character/AICharacterHeadAimingComponent.c` | `AICharacterHeadAimingComponent`, `AICharacterHeadAimingComponentClass` | 0 | 0 |
| `scripts/Game/generated/AI/Character/AICharacterMovementComponent.c` | `AICharacterMovementComponent`, `AICharacterMovementComponentClass` | 3 | 0 |
| `scripts/Game/generated/AI/ChimeraAIAgent.c` | `ChimeraAIAgent`, `ChimeraAIAgentClass` | 0 | 0 |
| `scripts/Game/generated/AI/ChimeraAIControlComponent.c` | `ChimeraAIControlComponent`, `ChimeraAIControlComponentClass` | 0 | 0 |
| `scripts/Game/generated/AI/ChimeraAIGroup.c` | `ChimeraAIGroup`, `ChimeraAIGroupClass` | 8 | 0 |
| `scripts/Game/generated/AI/ChimeraAIPathfindingComponent.c` | `ChimeraAIPathfindingComponent`, `ChimeraAIPathfindingComponentClass` | 0 | 0 |
| `scripts/Game/generated/AI/ChimeraAIVehicleControlComponent.c` | `ChimeraAIVehicleControlComponent`, `ChimeraAIVehicleControlComponentClass` | 0 | 0 |
| `scripts/Game/generated/AI/ChimeraAIWorld.c` | `ChimeraAIWorld`, `ChimeraAIWorldClass` | 11 | 0 |
| `scripts/Game/generated/AI/ChimeraCoverManagerComponent.c` | `ChimeraCoverManagerComponent`, `ChimeraCoverManagerComponentClass` | 2 | 0 |
| `scripts/Game/generated/AI/CoverManagerComponent.c` | `CoverManagerComponent`, `CoverManagerComponentClass` | 0 | 0 |
| `scripts/Game/generated/AI/DecoAiming.c` | `DecoAiming` | 0 | 0 |
| `scripts/Game/generated/AI/DecoCheckLOD.c` | `DecoCheckLOD` | 0 | 0 |
| `scripts/Game/generated/AI/DecoDangerEvent.c` | `DecoDangerEvent` | 0 | 0 |
| `scripts/Game/generated/AI/DecoIsInVehicle.c` | `DecoIsInVehicle` | 0 | 0 |
| `scripts/Game/generated/AI/Decorator.c` | `Decorator` | 0 | 0 |
| `scripts/Game/generated/AI/DecoratorEntity.c` | `DecoratorEntity` | 0 | 0 |
| `scripts/Game/generated/AI/DecoratorPathCompletedTest.c` | `DecoratorPathCompletedTest` | 0 | 0 |
| `scripts/Game/generated/AI/DecoratorScripted.c` | `DecoratorScripted` | 3 | 0 |
| `scripts/Game/generated/AI/DecoratorTestCanPerformSmartActions.c` | `DecoratorTestCanPerformSmartActions` | 0 | 0 |
| `scripts/Game/generated/AI/DecoratorTestDamageIsAlive.c` | `DecoratorTestDamageIsAlive` | 0 | 0 |
| `scripts/Game/generated/AI/DecoratorTestHasAimRequest.c` | `DecoratorTestHasAimRequest` | 0 | 0 |
| `scripts/Game/generated/AI/DecoratorTestHasAmmo.c` | `DecoratorTestHasAmmo` | 0 | 0 |
| `scripts/Game/generated/AI/DecoratorTestHasMoveRequest.c` | `DecoratorTestHasMoveRequest` | 0 | 0 |
| `scripts/Game/generated/AI/DecoratorTestHasWeapon.c` | `DecoratorTestHasWeapon` | 0 | 0 |
| `scripts/Game/generated/AI/DecoratorTestIsPerformingSmartAction.c` | `DecoratorTestIsPerformingSmartAction` | 0 | 0 |
| `scripts/Game/generated/AI/DecoratorTestIsWeaponRaised.c` | `DecoratorTestIsWeaponRaised` | 0 | 0 |
| `scripts/Game/generated/AI/DecoratorTestScripted.c` | `DecoratorTestScripted` | 1 | 0 |
| `scripts/Game/generated/AI/DecoratorTimedBase.c` | `DecoratorTimedBase` | 0 | 0 |
| `scripts/Game/generated/AI/DecoratorTimedDangerPerception.c` | `DecoratorTimedDangerPerception` | 0 | 0 |
| `scripts/Game/generated/AI/DecoratorWeaponObstructed.c` | `DecoratorWeaponObstructed` | 0 | 0 |
| `scripts/Game/generated/AI/DecoTestDistanceToEntity.c` | `DecoTestDistanceToEntity` | 0 | 0 |
| `scripts/Game/generated/AI/DecoTestOrder.c` | `DecoTestOrder` | 0 | 0 |
| `scripts/Game/generated/AI/DecoTestVariable.c` | `DecoTestVariable` | 0 | 0 |
| `scripts/Game/generated/AI/ForEachChild.c` | `ForEachChild` | 0 | 0 |
| `scripts/Game/generated/AI/InsectFlyMovementComponent.c` | `InsectFlyMovementComponent`, `InsectFlyMovementComponentClass` | 2 | 0 |
| `scripts/Game/generated/AI/MineManagerComponent.c` | `MineManagerComponent`, `MineManagerComponentClass` | 3 | 0 |
| `scripts/Game/generated/AI/NavmeshCustomLinkComponent.c` | `NavmeshCustomLinkComponent` | 1 | 0 |
| `scripts/Game/generated/AI/NavmeshCustomLinkComponentClass.c` | `NavmeshCustomLinkComponentClass` | 0 | 0 |
| `scripts/Game/generated/AI/NavmeshWorldComponent.c` | `NavmeshWorldComponent`, `NavmeshWorldComponentClass` | 5 | 0 |
| `scripts/Game/generated/AI/Node.c` | `Node` | 9 | 1 |
| `scripts/Game/generated/AI/NodePortsContainer.c` | `NodePortsContainer` | 0 | 0 |
| `scripts/Game/generated/AI/OnEvent.c` | `OnEvent` | 0 | 0 |
| `scripts/Game/generated/AI/Parallel.c` | `Parallel` | 0 | 0 |
| `scripts/Game/generated/AI/PathVisualizer.c` | `PathVisualizer`, `PathVisualizerClass` | 0 | 0 |
| `scripts/Game/generated/AI/Repeater.c` | `Repeater` | 0 | 0 |
| `scripts/Game/generated/AI/RoadNetworkBridgeComponent.c` | `RoadNetworkBridgeComponent` | 0 | 0 |
| `scripts/Game/generated/AI/RoadNetworkBridgeComponentClass.c` | `RoadNetworkBridgeComponentClass` | 0 | 0 |
| `scripts/Game/generated/AI/RootNode.c` | `RootNode` | 0 | 0 |
| `scripts/Game/generated/AI/RunBT.c` | `RunBT` | 0 | 0 |
| `scripts/Game/generated/AI/RunOnce.c` | `RunOnce` | 0 | 0 |
| `scripts/Game/generated/AI/RunOnEntity.c` | `RunOnEntity` | 0 | 0 |
| `scripts/Game/generated/AI/Selector.c` | `Selector` | 0 | 0 |
| `scripts/Game/generated/AI/Sequence.c` | `Sequence` | 0 | 0 |
| `scripts/Game/generated/AI/SingleInputPortContainer.c` | `SingleInputPortContainer` | 0 | 0 |
| `scripts/Game/generated/AI/SingleOutputPortContainer.c` | `SingleOutputPortContainer` | 0 | 0 |
| `scripts/Game/generated/AI/SmartActions/AISmartActionComponent.c` | `AISmartActionComponent` | 9 | 0 |
| `scripts/Game/generated/AI/SmartActions/AISmartActionComponentClass.c` | `AISmartActionComponentClass` | 0 | 0 |
| `scripts/Game/generated/AI/Switch.c` | `Switch` | 0 | 0 |
| `scripts/Game/generated/AIKnowledgeComponent.c` | `AIKnowledgeComponent`, `AIKnowledgeComponentClass` | 0 | 0 |

## Group nodes

| Script | Classes | Methods | Fields |
|---|---|---:|---:|
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AIAllocateActionsForDefendActivity.c` | `SCR_AIAllocateActionsForDefendActivity` | 7 | 7 |
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AIClearActionsForDefendActivity.c` | `SCR_AIClearActionsForDefendActivity` | 5 | 10 |
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AIDecideActivity.c` | `SCR_AIDecideActivity` | 4 | 3 |
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AIDecoIsGroupInitializing.c` | `SCR_AIDecoIsGroupInitializing` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AIDecoOnWaypointChanged.c` | `SCR_AIDecoOnWaypointChanged` | 4 | 1 |
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AIDecoTestIsAgentInGroup.c` | `SCR_AIDecoTestIsAgentInGroup` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AIDecoTestIsGroup.c` | `SCR_AIDecoTestIsGroup` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AIDecoTestIsSlaveGroupOfEntity.c` | `SCR_AIDecoTestIsSlaveGroupOfEntity` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AIDecoTestIsWaypoint.c` | `SCR_AIDecoTestIsWaypoint` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AIDeploySmoke.c` | `SCR_AIDeploySmokeCover` | 3 | 1 |
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AIFindMedic.c` | `SCR_AIFindMedic` | 5 | 0 |
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AIFindResupplier.c` | `SCR_AIFindResupplier` | 6 | 1 |
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AIFindSmartActions.c` | `SCR_AIFindSmartActions` | 5 | 2 |
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AIFindTurrets.c` | `SCR_AIFindTurrets` | 5 | 2 |
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AIGetMyGroup.c` | `BtVariableGroup`, `SCR_AIGetMyGroup` | 4 | 1 |
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AIGetOverwatchMembers.c` | `SCR_AIGetOverwatchMembers` | 8 | 2 |
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AIOnWaypointPropertiesChange.c` | `SCR_AIOnWaypointPropertiesChange` | 6 | 5 |
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AIProcessFailedMovementResult.c` | `SCR_AIProcessFailedMovementResult` | 9 | 4 |
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AISetGroupControlMode.c` | `SCR_AISetGroupControlMode` | 3 | 2 |
| `scripts/Game/AI/ScriptedNodes/Groups/SCR_AISetGroupFromation.c` | `SCR_AISetGroupFormation` | 2 | 4 |

## Groups and orders

| Script | Classes | Methods | Fields |
|---|---|---:|---:|
| `scripts/Game/AI/Group/AISpawnerGroupFaction.c` | `SCR_AISpawnerGroupFaction`, `SCR_AISpawnerGroupFactionClass` | 1 | 1 |
| `scripts/Game/AI/Group/SCR_AIAnimationWaypoint.c` | `SCR_AIAnimationParameters`, `SCR_AIAnimationScript`, `SCR_AIAnimationWaypoint`, `SCR_AIAnimationWaypointClass`, `SCR_AIAnimationWaypointParameters`, `SCR_AIAnimationWaypointState` | 19 | 13 |
| `scripts/Game/AI/Group/SCR_AIGroupFireteam.c` | `SCR_AIGroupFireteam`, `SCR_AIGroupFireteamVehicleBase`, `SCR_AIGroupFireteamVehicleCargo`, `SCR_AIGroupFireteamVehicleCrew` | 14 | 5 |
| `scripts/Game/AI/Group/SCR_AIGroupFireteamLock.c` | `SCR_AIGroupFireteamLock` | 10 | 2 |
| `scripts/Game/AI/Group/SCR_AIGroupFireteamManager.c` | `SCR_AIGroupFireteamManager` | 25 | 3 |
| `scripts/Game/AI/Group/SCR_AIGroupPerception.c` | `SCR_AIGroupPerception` | 27 | 6 |
| `scripts/Game/AI/Group/SCR_AIGroupTargetCluster.c` | `SCR_AIGroupTargetCluster`, `SCR_AIPolar`, `SCR_AITargetInfoPolar` | 8 | 10 |
| `scripts/Game/AI/Group/SCR_AIGroupTargetClusterProcessor.c` | `SCR_AIGroupTargetClusterProcessor` | 15 | 2 |
| `scripts/Game/AI/Group/SCR_AIGroupVehicle.c` | `SCR_AIGroupVehicle` | 10 | 9 |
| `scripts/Game/AI/Group/SCR_AIGroupVehicleManager.c` | `SCR_AIGroupVehicleManager` | 9 | 1 |
| `scripts/Game/AI/Group/SCR_AITargetClusterState.c` | `SCR_AITargetClusterState` | 4 | 16 |
| `scripts/Game/AI/Group/SCR_AIWaypoint.c` | `SCR_AIWaypoint`, `SCR_AIWaypointClass` | 10 | 5 |
| `scripts/Game/AI/Group/SCR_AIWaypointArtillerySupport.c` | `SCR_AIWaypointArtillerySupport`, `SCR_AIWaypointArtillerySupportClass`, `SCR_AIWaypointArtillerySupportState` | 12 | 8 |
| `scripts/Game/AI/Group/SCR_AIWaypointState.c` | `SCR_AIWaypointState` | 5 | 3 |
| `scripts/Game/AI/Group/SCR_BoardingEntityWaypoint.c` | `SCR_BoardingEntityWaypoint`, `SCR_BoardingEntityWaypointClass` | 4 | 1 |
| `scripts/Game/AI/Group/SCR_BoardingTimedWaypoint.c` | `SCR_BoardingTimedWaypoint`, `SCR_BoardingTimedWaypointClass` | 2 | 1 |
| `scripts/Game/AI/Group/SCR_BoardingWaypoint.c` | `SCR_AIBoardingParameters`, `SCR_AIBoardingWaypointParameters`, `SCR_BoardingWaypoint`, `SCR_BoardingWaypointClass` | 5 | 9 |
| `scripts/Game/AI/Group/SCR_DefendWaypoint.c` | `SCR_AIDefendWaypointState`, `SCR_DefendWaypoint`, `SCR_DefendWaypointClass` | 10 | 5 |
| `scripts/Game/AI/Group/SCR_DefendWaypointPreset.c` | `SCR_DefendWaypointPreset`, `SCR_DefendWaypointPresetClass` | 8 | 7 |
| `scripts/Game/AI/Group/SCR_DeploySmokeCoverWaypoint.c` | `SCR_DeploySmokeCoverWaypoint`, `SCR_DeploySmokeCoverWaypointClass`, `SCR_DeploySmokeCoverWaypointState` | 6 | 4 |
| `scripts/Game/AI/Group/SCR_EntityWaypoint.c` | `SCR_AIEntityWaypointParameters`, `SCR_EntityWaypoint`, `SCR_EntityWaypointClass` | 8 | 6 |
| `scripts/Game/AI/Group/SCR_LoadSuppliesWaypoint.c` | `SCR_LoadSuppliesWaypoint`, `SCR_LoadSuppliesWaypointClass`, `SCR_LoadSuppliesWaypointState` | 6 | 2 |
| `scripts/Game/AI/Group/SCR_SearchAndDestroyWaypoint.c` | `SCR_SearchAndDestroyWaypoint`, `SCR_SearchAndDestroyWaypointClass` | 1 | 0 |
| `scripts/Game/AI/Group/SCR_SuppliesTransferWaypoint.c` | `SCR_SuppliesTransferWaypoint`, `SCR_SuppliesTransferWaypointClass`, `SCR_SuppliesTransferWaypointState` | 10 | 14 |
| `scripts/Game/AI/Group/SCR_SuppressWaypoint.c` | `SCR_SuppressWaypoint`, `SCR_SuppressWaypointClass`, `SCR_SuppressWaypointState` | 8 | 3 |
| `scripts/Game/AI/Group/SCR_TimedWaypoint.c` | `SCR_AITimedWaypointParameters`, `SCR_TimedWaypoint`, `SCR_TimedWaypointClass` | 4 | 3 |
| `scripts/Game/AI/Group/SCR_TransportWaypoint.c` | `SCR_TransportWaypoint`, `SCR_TransportWaypointClass` | 6 | 5 |
| `scripts/Game/AI/Group/SCR_UnloadSuppliesWaypoint.c` | `SCR_UnloadSuppliesWaypoint`, `SCR_UnloadSuppliesWaypointClass`, `SCR_UnloadSuppliesWaypointState` | 4 | 0 |

## Inventory nodes

| Script | Classes | Methods | Fields |
|---|---|---:|---:|
| `scripts/Game/AI/ScriptedNodes/Inventory/SCR_AIDecoHasMagazineCount.c` | `SCR_AIDecoHasMagazineCount` | 6 | 5 |
| `scripts/Game/AI/ScriptedNodes/Inventory/SCR_AIDecoHasWeaponOfType.c` | `SCR_AIDecoHasWeaponOfType` | 7 | 4 |
| `scripts/Game/AI/ScriptedNodes/Inventory/SCR_AIDecoTestHasMagazines.c` | `SCR_AIDecoTestHasMagazines` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Inventory/SCR_AIDropMagazines.c` | `SCR_AIDropMagazines` | 6 | 4 |
| `scripts/Game/AI/ScriptedNodes/Inventory/SCR_AIFindArsenalWithPrefab.c` | `SCR_AIFindArsenalWithPrefab` | 2 | 3 |
| `scripts/Game/AI/ScriptedNodes/Inventory/SCR_AIFindItemInInventory.c` | `SCR_AIFindItemInInventory` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Inventory/SCR_AIPickMagazines.c` | `SCR_AIPickMagazines` | 5 | 4 |
| `scripts/Game/AI/ScriptedNodes/Inventory/SCR_AISpawnMagazines.c` | `SCR_AISpawnMagazines` | 5 | 4 |
| `scripts/Game/AI/ScriptedNodes/Inventory/SCR_AITakeItemFromArsenal.c` | `SCR_AITakeItemFromArsenal`, `SCR_AITakeItemFromArsenal_InventoryCallback` | 3 | 3 |
| `scripts/Game/AI/ScriptedNodes/Inventory/SCR_AIToggleFlashlights.c` | `SCR_AIToggleFlashlights`, `SCR_AIToggleFlashlightsOnAbort`, `SCR_AIToggleFlashlightsOnSimulate` | 11 | 3 |

## Movement and locomotion

| Script | Classes | Methods | Fields |
|---|---|---:|---:|
| `scripts/Game/AI/Movement/SCR_AICalculateCoverQueryProps_CombatMove.c` | `SCR_AICalculateCoverQueryProps_CombatMove` | 3 | 4 |
| `scripts/Game/AI/Movement/SCR_AICalculateNextCombatMovePos.c` | `SCR_AICalculateNextCombatMovePos` | 2 | 0 |
| `scripts/Game/AI/Movement/SCR_AICombatMoveLogic_Attack.c` | `SCR_AICombatMoveLogic_Attack`, `SCR_AICombatMoveLogic_Suppressive`, `SCR_AICombatMoveLogicBase` | 41 | 21 |
| `scripts/Game/AI/Movement/SCR_AICombatMoveLogic_HideFromThreatSystem.c` | `SCR_AICombatMoveLogic_HideFromThreatSystem` | 7 | 9 |
| `scripts/Game/AI/Movement/SCR_AICombatMoveLogic_HideFromUnknownFire.c` | `SCR_AICombatMoveLogic_HideFromUnknownFire` | 5 | 4 |
| `scripts/Game/AI/Movement/SCR_AICombatMoveLogic_MoveFromGrenade.c` | `SCR_AICombatMoveLogic_MoveFromGrenade` | 5 | 1 |
| `scripts/Game/AI/Movement/SCR_AICombatMoveLogic_MoveFromIncomingVehicle.c` | `SCR_AICombatMoveLogic_MoveFromIncomingVehicle` | 5 | 2 |
| `scripts/Game/AI/Movement/SCR_AICombatMoveLogic_MovingCommander.c` | `SCR_AICombatMoveLogicVehicleGunner_Attack`, `SCR_AICombatMoveLogicVehicleGunner_Suppressive`, `SCR_AICombatMoveLogicVehicleGunnerBase` | 27 | 16 |
| `scripts/Game/AI/Movement/SCR_AICombatMoveRequest.c` | `SCR_AICombatMoveRequest_ChangeStance`, `SCR_AICombatMoveRequest_ChangeStanceInCover`, `SCR_AICombatMoveRequest_Move`, `SCR_AICombatMoveRequest_Stop`, `SCR_AICombatMoveRequestBase` | 10 | 31 |
| `scripts/Game/AI/Movement/SCR_AICombatMoveRequest_Move_InvokeOnMovementStarted.c` | `SCR_AICombatMoveRequest_Move_InvokeOnMovementStarted` | 1 | 0 |
| `scripts/Game/AI/Movement/SCR_AICombatMoveState.c` | `SCR_AICombatMoveState` | 17 | 10 |
| `scripts/Game/AI/Movement/SCR_AICombatMoveUtils.c` | `SCR_AICombatMoveUtils` | 3 | 0 |
| `scripts/Game/AI/Movement/SCR_AICreateBasicCoverQueryProps.c` | `SCR_AICreateBasicCoverQueryProps` | 1 | 3 |
| `scripts/Game/AI/Movement/SCR_AICreateDefendBehaviorCoverQueryProps.c` | `SCR_AICreateDefendBehaviorCoverQueryProps` | 1 | 1 |
| `scripts/Game/AI/Movement/SCR_AIDecoCombatMove_AimingAllowed.c` | `SCR_AIDecoCombatMove_AimingAllowed` | 1 | 2 |
| `scripts/Game/AI/Movement/SCR_AIDecoCombatMove_Moving.c` | `SCR_AIDecoCombatMove_Moving` | 1 | 1 |
| `scripts/Game/AI/Movement/SCR_AIEndProcessCombatMoveRequest.c` | `SCR_AIEndProcessCombatMoveRequest` | 3 | 2 |
| `scripts/Game/AI/Movement/SCR_AIGetCombatMoveRequestParameters.c` | `SCR_AIGetCombatMoveRequestParameters_ChangeStance`, `SCR_AIGetCombatMoveRequestParameters_ChangeStanceInCover`, `SCR_AIGetCombatMoveRequestParameters_Move`, `SCR_AIGetCombatMoveRequestParameters_Step`, `SCR_AIGetCombatMoveRequestParametersBase` | 9 | 0 |
| `scripts/Game/AI/Movement/SCR_AIGetCombatMoveState.c` | `SCR_AIGetCombatMoveState` | 2 | 1 |
| `scripts/Game/AI/Movement/SCR_AIProcessCombatMoveRequest.c` | `SCR_AIProcessCombatMoveRequest` | 4 | 1 |
| `scripts/Game/AI/Movement/SCR_AIResetCombatMoveState.c` | `SCR_AIResetCombatMoveState` | 1 | 1 |
| `scripts/Game/AI/Movement/SCR_AISetCombatMoveRequestState.c` | `SCR_AISetCombatMoveRequestFailReason`, `SCR_AISetCombatMoveRequestState` | 4 | 2 |
| `scripts/Game/AI/Movement/SCR_AISetCombatMoveState.c` | `SCR_AISetCombatMoveState` | 3 | 14 |
| `scripts/Game/AI/Movement/SCR_AIUpdateCombatMoveStateTimers.c` | `SCR_AIUpdateCombatMoveStateTimers` | 4 | 1 |
| `scripts/Game/AI/Movement/SCR_AIWaitCombatMoveRequest.c` | `SCR_AIWaitCombatMoveRequest` | 2 | 2 |
| `scripts/Game/AI/Movement/SCR_CreateAIExtraMoveParams.c` | `SCR_CreateAIExtraMoveParams` | 2 | 2 |
| `scripts/Game/AI/Movement/SCR_CreateAIExtraMoveParams_CombatMove.c` | `SCR_CreateAIExtraMoveParams_CombatMove` | 1 | 1 |

## Other scripted nodes

| Script | Classes | Methods | Fields |
|---|---|---:|---:|
| `scripts/Game/AI/ScriptedNodes/Behavior/SCR_AIAllowLookAction.c` | `SCR_AIAllowLookAction` | 3 | 2 |
| `scripts/Game/AI/ScriptedNodes/Behavior/SCR_AIBehaviorTask.c` | `SCR_AIActionTask` | 2 | 1 |
| `scripts/Game/AI/ScriptedNodes/Behavior/SCR_AICompleteAction.c` | `SCR_AICompleteAction` | 3 | 0 |
| `scripts/Game/AI/ScriptedNodes/Behavior/SCR_AICompleteLookAction.c` | `SCR_AICompleteLookAction` | 1 | 1 |
| `scripts/Game/AI/ScriptedNodes/Behavior/SCR_AIDecoBehaviorAllowsLooking.c` | `SCR_AIDecoBehaviorAllowsLooking` | 3 | 1 |
| `scripts/Game/AI/ScriptedNodes/Behavior/SCR_AIDecoHasActionOfType.c` | `SCR_AIDecoHasActionOfType` | 4 | 2 |
| `scripts/Game/AI/ScriptedNodes/Behavior/SCR_AIDecoTestActivityIsFollow.c` | `SCR_AIDecoTestActivityIsFollow` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Behavior/SCR_AIDecoTestDoorIsOpen.c` | `SCR_AIDecoTestDoorIsConditionWithSiblings`, `SCR_AIDecoTestDoorIsOpen`, `SCR_AIDecoTestDoorIsOpeningWithSiblings`, `SCR_AIDecoTestDoorIsOpenWithSiblings` | 6 | 2 |
| `scripts/Game/AI/ScriptedNodes/Behavior/SCR_AIDecoTestIsAvailable.c` | `SCR_AIDecoTestIsAvailable` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Behavior/SCR_AIFailAction.c` | `SCR_AIFailAction` | 3 | 1 |
| `scripts/Game/AI/ScriptedNodes/Behavior/SCR_AIFollowEntityPath.c` | `SCR_AIFollowEntityPath` | 4 | 3 |
| `scripts/Game/AI/ScriptedNodes/Behavior/SCR_AIGetActionParameters.c` | `SCR_AIFireIllumFlareBehaviorParameters`, `SCR_AIGetActionParameters`, `SCR_AIGetAttackBehaviorParameters`, `SCR_AIGetDefendActivityParameters`, `SCR_AIGetDefendBehaviorParameters`, `SCR_AIGetFlyHelicopterParameters`, `SCR_AIGetFollowActivityParameters`, `SCR_AIGetGetInActivityParameters`, `SCR_AIGetGetInVehicleBehaviorParameters`, `SCR_AIGetGetOutActivityParameters`, `SCR_AIGetHealWaitBehaviorParameters`, `SCR_AIGetInvestigateBehaviorParameters`, `SCR_AIGetMedicHealBehaviorParameters`, `SCR_AIGetMoveActivityParameters`, `SCR_AIGetMoveFromDangerBehaviorParameters`, `SCR_AIGetMoveFromUnsafeAreaBehaviorParameters`, `SCR_AIGetMoveIndividuallyBehaviorParameters`, `SCR_AIGetOutVehicleBehaviorParameters`, `SCR_AIGetPerformActionActivityParameters`, `SCR_AIGetPerformActionBehaviorParameters`, `SCR_AIGetResupplyActivityParameters`, `SCR_AIGetRetreatWhileLookAtBehaviorParameters`, `SCR_AIGetSuppressActivityParameters`, `SCR_AIGetSuppressBehaviorParameters`, `SCR_AIGetThrowGrenadeToBehaviorParameters`, `SCR_AIGetUnflipActivityParameters`, `SCR_AIUnflipVehicleBehaviorParameters` | 4 | 0 |
| `scripts/Game/AI/ScriptedNodes/Behavior/SCR_AIGetActionPriorityLevel.c` | `SCR_AIGetActionPriorityLevel` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Behavior/SCR_AIGetLookParameters.c` | `SCR_AIGetLookParameters` | 3 | 2 |
| `scripts/Game/AI/ScriptedNodes/Behavior/SCR_AISetActionParameters.c` | `SCR_AISetActionParameters`, `SCR_AISetAttackBehaviorParameters`, `SCR_AISetDefendActivityParameters`, `SCR_AISetGetInActivityParameters`, `SCR_AISetMoveActivityParameters` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Behavior/SCR_AISetBehaviorAllowLook.c` | `SCR_AISetBehaviorAllowLook` | 3 | 2 |
| `scripts/Game/AI/ScriptedNodes/Behavior/SCR_AISetBehaviorInterruptable.c` | `SCR_AISetBehaviorInterruptable` | 4 | 1 |
| `scripts/Game/AI/ScriptedNodes/Behavior/SCR_AISuspendAction.c` | `SCR_AISuspendAction` | 3 | 0 |
| `scripts/Game/AI/ScriptedNodes/Debug/SCR_AIDebugCounter.c` | `SCR_AIDebugCounter` | 8 | 4 |
| `scripts/Game/AI/ScriptedNodes/Debug/SCR_AIDebugTask.c` | `SCR_AIDebugTask` | 5 | 3 |
| `scripts/Game/AI/ScriptedNodes/Debug/SCR_AIDecoProfiler.c` | `SCR_AIDecoProfiler` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Debug/SCR_AIDrawDebugSphere.c` | `SCR_AIDrawDebugSphere` | 4 | 2 |
| `scripts/Game/AI/ScriptedNodes/Debug/SCR_AIDrawDebugVector.c` | `SCR_AIDrawDebugVector` | 4 | 0 |
| `scripts/Game/AI/ScriptedNodes/Debug/SCR_AIGetSplinePoint.c` | `SCR_AIGetSplinePoint` | 6 | 3 |
| `scripts/Game/AI/ScriptedNodes/Debug/SCR_AIPrintDebug.c` | `SCR_AIPrintDebug` | 4 | 0 |
| `scripts/Game/AI/ScriptedNodes/Debug/SCR_AIVisualizeDebug.c` | `SCR_AIVisualizeDebug` | 4 | 4 |
| `scripts/Game/AI/ScriptedNodes/Generated/SendGoalMessage.c` | `SCR_AISendGoalMessage_Animate`, `SCR_AISendGoalMessage_ArtillerySupport`, `SCR_AISendGoalMessage_Attack`, `SCR_AISendGoalMessage_AttackCluster`, `SCR_AISendGoalMessage_AttackClusterDone`, `SCR_AISendGoalMessage_Cancel`, `SCR_AISendGoalMessage_Defend`, `SCR_AISendGoalMessage_FireIllumFlareAt`, `SCR_AISendGoalMessage_Flee`, `SCR_AISendGoalMessage_Follow`, `SCR_AISendGoalMessage_GetIn`, `SCR_AISendGoalMessage_GetOut`, `SCR_AISendGoalMessage_Heal`, `SCR_AISendGoalMessage_HealWait`, `SCR_AISendGoalMessage_Investigate`, `SCR_AISendGoalMessage_KeepFormation`, `SCR_AISendGoalMessage_Move`, `SCR_AISendGoalMessage_OpenNavlinkDoor`, `SCR_AISendGoalMessage_PerformAction`, `SCR_AISendGoalMessage_PickupInventoryItems`, `SCR_AISendGoalMessage_ProvideAmmo`, `SCR_AISendGoalMessage_Retreat`, `SCR_AISendGoalMessage_SeekAndDestroy`, `SCR_AISendGoalMessage_Suppress`, `SCR_AISendGoalMessage_ThrowGrenadeTo`, `SCR_AISendGoalMessage_UnflipVehicle` | 52 | 66 |
| `scripts/Game/AI/ScriptedNodes/Generated/SendInfoMessage.c` | `SCR_AISendInfoMessage_FoundCorpse`, `SCR_AISendInfoMessage_HealFailed`, `SCR_AISendInfoMessage_NoAmmo`, `SCR_AISendInfoMessage_SitRep`, `SCR_AISendInfoMessage_Target`, `SCR_AISendInfoMessage_UnderFire`, `SCR_AISendInfoMessage_Wounded` | 7 | 0 |
| `scripts/Game/AI/ScriptedNodes/Generated/SendOrder.c` | `SCR_AISendOrder_AIState`, `SCR_AISendOrder_MovementType`, `SCR_AISendOrder_ReturnToDefault`, `SCR_AISendOrder_Stance`, `SCR_AISendOrder_UnitState`, `SCR_AISendOrder_WeaponRaised`, `SCR_AISendOrder_WeaponType` | 13 | 6 |
| `scripts/Game/AI/ScriptedNodes/Logical/DecoratorScripted_IsEqual.c` | `DecoratorScripted_IsEqual` | 4 | 0 |
| `scripts/Game/AI/ScriptedNodes/Logical/SCR_AIDecoDistanceHysteresis.c` | `SCR_AIDecoDistanceHysteresis` | 6 | 3 |
| `scripts/Game/AI/ScriptedNodes/Logical/SCR_AIDecoVectorDistance.c` | `SCR_AIDecoVectorDistance` | 1 | 1 |
| `scripts/Game/AI/ScriptedNodes/Logical/SCR_AITaskTimer.c` | `SCR_AITaskTimer` | 6 | 1 |
| `scripts/Game/AI/ScriptedNodes/Logical/SCR_AITaskTimerGate.c` | `SCR_AITaskTimerGate` | 5 | 0 |
| `scripts/Game/AI/ScriptedNodes/Messages/SCR_AIMessage.c` | `SCR_AIMessage_ActionFailed`, `SCR_AIMessage_Animate`, `SCR_AIMessage_ArtillerySupport`, `SCR_AIMessage_Attack`, `SCR_AIMessage_AttackCluster`, `SCR_AIMessage_AttackClusterDone`, `SCR_AIMessage_Cancel`, `SCR_AIMessage_CoverCluster`, `SCR_AIMessage_Defend`, `SCR_AIMessage_FireIllumFlareAt`, `SCR_AIMessage_Flee`, `SCR_AIMessage_Follow`, `SCR_AIMessage_FoundCorpse`, `SCR_AIMessage_GetIn`, `SCR_AIMessage_GetOut`, `SCR_AIMessage_Heal`, `SCR_AIMessage_HealFailed`, `SCR_AIMessage_HealWait`, `SCR_AIMessage_Investigate`, `SCR_AIMessage_KeepFormation`, `SCR_AIMessage_Move`, `SCR_AIMessage_NoAmmo`, `SCR_AIMessage_OpenNavlinkDoor`, `SCR_AIMessage_PerformAction`, `SCR_AIMessage_PickupInventoryItems`, `SCR_AIMessage_ProvideAmmo`, `SCR_AIMessage_Retreat`, `SCR_AIMessage_SeekAndDestroy`, `SCR_AIMessage_SitRep`, `SCR_AIMessage_Suppress`, `SCR_AIMessage_Target`, `SCR_AIMessage_ThrowGrenadeTo`, `SCR_AIMessage_UnderFire`, `SCR_AIMessage_UnflipVehicle`, `SCR_AIMessage_Vehicle`, `SCR_AIMessage_Wounded`, `SCR_AIMessageBase`, `SCR_AIMessageGoal`, `SCR_AIMessageInfo` | 64 | 62 |
| `scripts/Game/AI/ScriptedNodes/Messages/SCR_AISendGoalMessage.c` | `SCR_AISendGoalMessage` | 2 | 3 |
| `scripts/Game/AI/ScriptedNodes/Messages/SCR_AISendInfoMessage.c` | `SCR_AISendInfoMessage`, `SCR_AISendMessage_ActionFailed`, `SCR_AISendMessage_HealFailed` | 10 | 2 |
| `scripts/Game/AI/ScriptedNodes/Messages/SCR_AISendMessage.c` | `SCR_AISendMessageBase`, `SCR_AISendMessageGeneric` | 8 | 7 |
| `scripts/Game/AI/ScriptedNodes/Messages/SCR_AITalk.c` | `SCR_AITalk` | 8 | 6 |
| `scripts/Game/AI/ScriptedNodes/Orders/SCR_AIOrder.c` | `SCR_AIOrder_AIState`, `SCR_AIOrder_MovementType`, `SCR_AIOrder_ReturnToDefault`, `SCR_AIOrder_Stance`, `SCR_AIOrder_Unit_State`, `SCR_AIOrder_WeaponRaised`, `SCR_AIOrder_WeaponType`, `SCR_AIOrderBase` | 23 | 9 |
| `scripts/Game/AI/ScriptedNodes/Orders/SCR_AIProcessOrder.c` | `SCR_AIProcessOrder` | 6 | 3 |
| `scripts/Game/AI/ScriptedNodes/Orders/SCR_AISendOrder.c` | `SCR_AISendOrder` | 3 | 1 |
| `scripts/Game/AI/ScriptedNodes/SCR_AIActivateAllBirds.c` | `SCR_AIActivateAllBirds` | 4 | 1 |
| `scripts/Game/AI/ScriptedNodes/SCR_AIDayNightTest.c` | `SCR_AIDayNightTest` | 3 | 3 |
| `scripts/Game/AI/ScriptedNodes/SCR_AIIsValidAction.c` | `SCR_AIIsValidAction` | 3 | 1 |
| `scripts/Game/AI/ScriptedNodes/SCR_AIUpdateExecutedAction.c` | `SCR_AIUpdateExecutedAction` | 3 | 1 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AIBaseTargetToTargetInfo.c` | `SCR_AIBaseTargetToTargetInfo` | 2 | 1 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AICheckEntityStance.c` | `SCR_AICheckEntityStance` | 10 | 9 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AICreateTargetInfo.c` | `SCR_AICreateTargetInfo` | 2 | 1 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AIDecoIsArrayEmpty.c` | `SCR_AIDecoIsArrayEmpty` | 2 | 0 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AIDecoTestCharacterWounded.c` | `SCR_AIDecoTestCharacterWounded` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AIDecoTestIsMovingTowardsMe.c` | `SCR_AIDecoTestIsMovingTowardsMe` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AIGetBaseTargetProperties.c` | `SCR_AIGetBaseTargetProperties` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AIGetEntityPosition.c` | `SCR_AIGetEntityPosition` | 2 | 2 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AIGetPosForward.c` | `SCR_AIGetPosForward` | 6 | 3 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AIGetPosForwardToTarget.c` | `SCR_AIGetPosForwardToTarget` | 8 | 4 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AIGetPositionAndDirection.c` | `SCR_AIGetPositionAndRotation` | 3 | 0 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AIGetRandomLookPosition.c` | `SCR_AIGetRandomLookPosition` | 3 | 1 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AIGetRandomPoint.c` | `SCR_AIGetRandomPoint` | 6 | 2 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AIGetRandomPointInCircularSector.c` | `SCR_AIGetRandomPointInCircularSector` | 7 | 4 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AIGetRandomPointWithExclude.c` | `SCR_AIGetRandomPointWithExclude` | 6 | 5 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AIGetSidePosition.c` | `SCR_AIGetSidePosition` | 6 | 3 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AIGetSuppressionVolumePosition.c` | `SCR_AIGetSuppressionVolumeCenterPosition`, `SCR_AIGetSuppressionVolumeLine` | 4 | 3 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AIGetTargetInfoProperties.c` | `SCR_AIGetTargetInfoProperties` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AIGetTargetSuppressionVolume.c` | `SCR_AIGetTargetSuppressionVolume` | 3 | 3 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AISetPosition.c` | `BtVariableAISmartActionComponent`, `SCR_AISetPosition` | 6 | 2 |
| `scripts/Game/AI/ScriptedNodes/Utils/SCR_AIVectorTransform.c` | `SCR_AIVectorTransform` | 5 | 2 |

## Perception and reactions

| Script | Classes | Methods | Fields |
|---|---|---:|---:|
| `scripts/Game/AI/Reaction/Danger/SCR_AIDangerReaction.c` | `SCR_AIDangerReaction` | 1 | 1 |
| `scripts/Game/AI/Reaction/Danger/SCR_AIDangerReaction_DamageTaken.c` | `SCR_AIDangerReaction_DamageTaken` | 1 | 0 |
| `scripts/Game/AI/Reaction/Danger/SCR_AIDangerReaction_DoorMovement.c` | `SCR_AIDangerReaction_DoorMovement` | 1 | 0 |
| `scripts/Game/AI/Reaction/Danger/SCR_AIDangerReaction_Explosion.c` | `SCR_AIDangerReaction_Explosion` | 1 | 0 |
| `scripts/Game/AI/Reaction/Danger/SCR_AIDangerReaction_GrenadeLanding.c` | `SCR_AIDangerReaction_GrenadeLanding` | 7 | 0 |
| `scripts/Game/AI/Reaction/Danger/SCR_AIDangerReaction_MeleeDamageTaken.c` | `SCR_AIDangerReaction_MeleeDamageTaken` | 1 | 0 |
| `scripts/Game/AI/Reaction/Danger/SCR_AIDangerReaction_PhysicsContact.c` | `SCR_AIDangerReaction_PhysicsContact` | 1 | 0 |
| `scripts/Game/AI/Reaction/Danger/SCR_AIDangerReaction_ProjectileHit.c` | `SCR_AIDangerReaction_ProjectileHit` | 1 | 0 |
| `scripts/Game/AI/Reaction/Danger/SCR_AIDangerReaction_StartedBleeding.c` | `SCR_AIDangerReaction_StartedBleeding` | 1 | 0 |
| `scripts/Game/AI/Reaction/Danger/SCR_AIDangerReaction_UnsafeArea.c` | `SCR_AIDangerReaction_UnsafeArea` | 1 | 0 |
| `scripts/Game/AI/Reaction/Danger/SCR_AIDangerReaction_Vehicle.c` | `SCR_AIDangerReaction_Vehicle` | 3 | 1 |
| `scripts/Game/AI/Reaction/Danger/SCR_AIDangerReaction_VehicleHorn.c` | `SCR_AIDangerReaction_VehicleHorn` | 1 | 0 |
| `scripts/Game/AI/Reaction/Danger/SCR_AIDangerReaction_WeaponFired.c` | `SCR_AIDangerReaction_WeaponFired` | 5 | 0 |
| `scripts/Game/AI/Reaction/SCR_AIGoalReaction.c` | `SCR_AIGoalReaction`, `SCR_AIGoalReaction_Animate`, `SCR_AIGoalReaction_ArtillerySupport`, `SCR_AIGoalReaction_Attack`, `SCR_AIGoalReaction_AttackCluster`, `SCR_AIGoalReaction_AttackClusterDone`, `SCR_AIGoalReaction_Cancel`, `SCR_AIGoalReaction_CoverCluster`, `SCR_AIGoalReaction_Defend`, `SCR_AIGoalReaction_FireIllumFlareAt`, `SCR_AIGoalReaction_Follow`, `SCR_AIGoalReaction_GetInVehicle`, `SCR_AIGoalReaction_GetOutVehicle`, `SCR_AIGoalReaction_Heal`, `SCR_AIGoalReaction_HealWait`, `SCR_AIGoalReaction_Investigate`, `SCR_AIGoalReaction_Move`, `SCR_AIGoalReaction_MoveInFormation`, `SCR_AIGoalReaction_OpenNavlinkDoor`, `SCR_AIGoalReaction_PerformAction`, `SCR_AIGoalReaction_PickupInventoryItems`, `SCR_AIGoalReaction_ProvideAmmo`, `SCR_AIGoalReaction_SeekAndDestroy`, `SCR_AIGoalReaction_Suppress`, `SCR_AIGoalReaction_ThrowGrenadeTo`, `SCR_AIGoalReaction_UnflipVehicle` | 33 | 2 |
| `scripts/Game/AI/Reaction/SCR_AIInfoReaction.c` | `SCR_AIInfoReaction`, `SCR_AIInfoReaction_FoundCorpse`, `SCR_AIInfoReaction_NoAmmo`, `SCR_AIInfoReaction_UnderFire`, `SCR_AIInfoReaction_Wounded` | 2 | 2 |
| `scripts/Game/AI/Reaction/SCR_AIReactionBase.c` | `SCR_AIIdleReaction`, `SCR_AIObserveThreatSystemReaction`, `SCR_AIReactionBase`, `SCR_AIWaitReaction` | 5 | 1 |
| `scripts/Game/AI/Reaction/SCR_AITargetReaction.c` | `SCR_AITargetReaction_RetreatFromEnemy`, `SCR_AITargetReaction_SelectedTargetChanged`, `SCR_AITargetReaction_SelectedTargetChangedBase`, `SCR_AITargetReaction_Unknown`, `SCR_AITargetReactionBase` | 7 | 0 |

## Scenario framework AI

| Script | Classes | Methods | Fields |
|---|---|---:|---:|
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ContainerAIActionTitle.c` | `SCR_ContainerAIActionTitle` | 2 | 0 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkActionAI.c` | `SCR_ScenarioFrameworkActionAI` | 2 | 3 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIAction.c` | `SCR_ScenarioFrameworkAIAction` | 2 | 3 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIActionChangeAttachedAI.c` | `SCR_ScenarioFrameworkAIActionChangeAttachedAI` | 1 | 2 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIActionDisableLOD.c` | `SCR_ScenarioFrameworkAIActionDisableLOD` | 1 | 1 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIActionEnableAI.c` | `SCR_ScenarioFrameworkAIActionEnableAI` | 1 | 1 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIActionJoinGroup.c` | `SCR_ScenarioFrameworkAIActionJoinGroup` | 1 | 2 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIActionMoveAIIntoVehicle.c` | `SCR_ScenarioFrameworkAIActionMoveAIIntoVehicle` | 3 | 9 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIActionOnAgentCountChanged.c` | `SCR_ScenarioFrameworkAIActionOnAgentCountChanged` | 5 | 5 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIActionOnAnimationWaypointStarted.c` | `SCR_ScenarioFrameworkAIActionOnAnimationWaypointStarted` | 6 | 8 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIActionOnThreatStateChanged.c` | `SCR_ScenarioFrameworkAIActionOnThreatStateChanged` | 3 | 5 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIActionOnWaypointCompleted.c` | `SCR_ScenarioFrameworkAIActionOnWaypointCompleted` | 4 | 6 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIActionSetCombatType.c` | `SCR_ScenarioFrameworkAIActionSetCombatType` | 0 | 0 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIActionSetFormation.c` | `SCR_ScenarioFrameworkAIActionSetFormation` | 1 | 1 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIActionSetGroupCombatMode.c` | `SCR_ScenarioFrameworkAIActionSetGroupCombatMode` | 1 | 1 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIActionSetHoldFire.c` | `SCR_ScenarioFrameworkAIActionSetHoldFire` | 0 | 0 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIActionSetMaxAutonomousDistance.c` | `SCR_ScenarioFrameworkAIActionSetMaxAutonomousDistance` | 1 | 1 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIActionSetPerceptionFactor.c` | `SCR_ScenarioFrameworkAIActionSetPerceptionFactor` | 1 | 1 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIActionSetSkill.c` | `SCR_ScenarioFrameworkAIActionSetSkill` | 1 | 1 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIActionShootFlare.c` | `SCR_ScenarioFrameworkAIActionShootFlare` | 2 | 2 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIActionSplitGroup.c` | `SCR_ScenarioFrameworkAIActionSplitGroup` | 2 | 4 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIActionToggleLights.c` | `SCR_ScenarioFrameworkAIActionToggleLights` | 2 | 2 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIAddDummyPriorityAction.c` | `SCR_ScenarioFrameworkAIAddDummyPriorityAction` | 1 | 1 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIAddSetting.c` | `SCR_ScenarioFrameworkAIAddSetting` | 2 | 2 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIAddWaypoint.c` | `SCR_ScenarioFrameworkAIAddWaypoint` | 3 | 4 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIFailDummyPriorityAction.c` | `SCR_ScenarioFrameworkAIFailDummyPriorityAction` | 1 | 0 |
| `scripts/Game/ScenarioFramework/Actions/AIActions/SCR_ScenarioFrameworkAIThreatStateCondition.c` | `SCR_ScenarioFrameworkAIThreatStateCondition` | 1 | 2 |

## Settings

| Script | Classes | Methods | Fields |
|---|---|---:|---:|
| `scripts/Game/AI/Settings/SCR_AICharacterLightInteractionSetting.c` | `SCR_AICharacterLightInteractionSetting`, `SCR_AICharacterLightInteractionSettingBase` | 5 | 2 |
| `scripts/Game/AI/Settings/SCR_AICharacterMovementSpeedSetting.c` | `SCR_AICharacterMovementSpeedSetting`, `SCR_AICharacterMovementSpeedSetting_Range`, `SCR_AICharacterMovementSpeedSettingBase` | 9 | 4 |
| `scripts/Game/AI/Settings/SCR_AICharacterSetting.c` | `SCR_AICharacterSetting`, `SCR_AICharacterSettingWithCause` | 2 | 2 |
| `scripts/Game/AI/Settings/SCR_AICharacterStanceSetting.c` | `SCR_AICharacterStanceSetting`, `SCR_AICharacterStanceSetting_Range`, `SCR_AICharacterStanceSettingBase` | 9 | 4 |
| `scripts/Game/AI/Settings/SCR_AIGroupCharactersMovementSpeedSetting.c` | `SCR_AIGroupCharactersMovementSpeedSetting`, `SCR_AIGroupCharactersMovementSpeedSettingBase` | 5 | 2 |
| `scripts/Game/AI/Settings/SCR_AIGroupCombatModeSetting.c` | `SCR_AIGroupCombatModeSetting`, `SCR_AIGroupCombatModeSettingBase` | 6 | 2 |
| `scripts/Game/AI/Settings/SCR_AIGroupFormationSetting.c` | `SCR_AIGroupFormationSetting`, `SCR_AIGroupFormationSettingBase` | 5 | 2 |
| `scripts/Game/AI/Settings/SCR_AIGroupSetting.c` | `SCR_AIGroupSetting`, `SCR_AIGroupSettingWithCause` | 2 | 2 |
| `scripts/Game/AI/Settings/SCR_AISetting.c` | `SCR_AISettingBase`, `SCR_AISettingOriginPriorityTable` | 20 | 9 |

## Soldier nodes

| Script | Classes | Methods | Fields |
|---|---|---:|---:|
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIChangeUnitState.c` | `SCR_AIChangeUnitState` | 6 | 2 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AICharacterLeanOnAbort.c` | `SCR_AICharacterLeanOnAbort` | 6 | 1 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AICharacterSetMovementSpeed.c` | `SCR_AICharacterSetMovementSpeed` | 5 | 3 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AICharacterStats.c` | `SCR_AICharacterStats` | 1 | 1 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AICinematicLookAt.c` | `SCR_AICinematicLookAt` | 3 | 9 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AICombatTargetGetterTask.c` | `SCR_AICombatTargetGetterTask`, `SCR_AIGetCurrentEnemy`, `SCR_AIGetLastSeenEnemy` | 11 | 2 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIDecideBehavior.c` | `SCR_AIDecideBehavior` | 4 | 4 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIDecoCombatEnemy.c` | `SCR_AIDecoCombatEnemy`, `SCR_AIDecoCurrentEnemy`, `SCR_AIDecoLastSeenEnemy` | 7 | 1 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIDecoCombatMode.c` | `SCR_AIDecoCombatMode` | 4 | 2 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIDecoHasRole.c` | `SCR_AIDecoHasRole` | 4 | 1 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIDecoIsAboveThreatLevel.c` | `SCR_AIDecoIsAboveThreatLevel` | 5 | 2 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIDecoMachinegunnerBipod.c` | `SCR_AIDecoMachinegunnerBipod` | 2 | 2 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIDecoSuppressiveFire.c` | `SCR_AIDecoSuppressiveFire` | 3 | 0 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIDecoTestIsEnteringOrLeavingVehicle.c` | `SCR_AIDecoTestIsEnteringOrLeavingVehicle` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIDecoTestIsLeader.c` | `SCR_AIDecoTestIsLeader` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIDecoTimeSinceTargetDetected.c` | `SCR_AIDecoTimeSinceTargetDetected` | 4 | 2 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIFindTargetToLookAt.c` | `SCR_AIFindTagetToLookAt` | 4 | 5 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIGetCombatMovementParameters.c` | `SCR_AIGetCombatMovementParameters` | 5 | 1 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIGetCoverIdleDuration.c` | `SCR_AIGetCoverIdleDuration` | 5 | 1 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIGetRandomCircumferencePosition.c` | `SCR_AIGetRandomCircumferencePosition` | 2 | 4 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIGetSmartActionSentinelParams.c` | `SCR_AIGetSmartActionSentinelParams` | 4 | 0 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIGetStanceFromThreat.c` | `SCR_AIGetStanceFromThreat` | 3 | 1 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIGetTarget.c` | `SCR_AIGetTarget` | 5 | 5 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIGetUnflipPosition.c` | `SCR_AIGetUnflipPosition` | 1 | 1 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIGroupSetMovementSpeed.c` | `SCR_AIGroupSetMovementSpeed` | 5 | 3 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIIsFriendlyInAim.c` | `SCR_AIIsFriendlyInAim` | 3 | 2 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIIsTargetVisible.c` | `SCR_AIIsTargetVisible` | 4 | 1 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AILimitStance.c` | `SCR_AILimitStance` | 2 | 3 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AILookAtPosition.c` | `SCR_AILookAtPosition` | 4 | 5 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIOpenDoor.c` | `SCR_AIOpenDoor` | 3 | 1 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIPerformSmartHealing.c` | `SCR_AIPerformSmartHealing` | 10 | 6 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIPerformSmartuserAction.c` | `SCR_AIPerformSmartUserAction` | 11 | 3 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIPlayItemGesture.c` | `SCR_AIPlayItemGesture` | 1 | 1 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AiSelectFireMode.c` | `SCR_AISelectFireMode` | 2 | 1 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AISetAIState.c` | `SCR_AISetAIState` | 5 | 1 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AISetGadgetRaisedMode.c` | `SCR_AISetGadgetRaisedMode` | 5 | 3 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AISetStance.c` | `SCR_AISetStance` | 5 | 3 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AISetWeaponRaised.c` | `SCR_AISetWeaponRaised` | 4 | 2 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AITakeGadgetInLeftHand.c` | `SCR_AITakeGadgetInLeftHand` | 11 | 9 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIToggleMaxLOD.c` | `SCR_AIToggleMaxLOD` | 11 | 3 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIUnEquipItems.c` | `SCR_AIUnEquipItems` | 8 | 3 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIUnflipVehicleTask.c` | `SCR_AIUnflipVehicleTask` | 6 | 8 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIUpdateTargetAttackData.c` | `SCR_AIUpdateTargetAttackData` | 11 | 12 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SCR_AIUpdateTargetSuppressionData.c` | `SCR_AIUpdateTargetSuppressionData` | 4 | 8 |
| `scripts/Game/AI/ScriptedNodes/Soldier/SetSmartActionReserved.c` | `SCR_AISetSmartActionReserved` | 5 | 0 |

## Vehicle nodes

| Script | Classes | Methods | Fields |
|---|---|---:|---:|
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIChangeCompartment.c` | `SCR_AIChangeCompartment` | 7 | 8 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIDecoAreVehiclesBurning.c` | `SCR_AIDecoAreVehiclesBurning` | 8 | 0 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIDecoIsCompartmentTypeAllowed.c` | `SCR_AIDecoIsCompartmentTypeAllowed` | 2 | 0 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIDecoTestAreAllocatedCompartmentsOccupied.c` | `SCR_AIDecoTestAreAllocatedCompartmentsOccupied` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIDecoTestCanGroupDriveVehicle.c` | `SCR_AIDecoTestCanGroupDriveVehicle` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIDecoTestIsDriverAliveInsideVehicle.c` | `SCR_AIDecoTestDriverAliveInsideVehicle` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIDecoTestIsEntityBurning.c` | `SCR_AIDecoTestIsEntityBurning` | 1 | 2 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIDecoTestIsInTurret.c` | `SCR_AIDecoTestIsInTurret` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIDecoTestIsInVehicle.c` | `SCR_AIDecoTestIsInVehicle` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIDecoTestIsInVehicleCondition.c` | `SCR_AIDecoTestIsInVehicleCondition` | 2 | 0 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIDecoTestIsOutOfVehicle.c` | `SCR_AIDecoTestIsOutOfVehicle` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIDecoTestIsOutVehicleCondition.c` | `SCR_AIDecoTestIsOutVehicleCondition` | 2 | 0 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIDecoTestIsVehicleFlipped.c` | `SCR_AIDecoTestIsVehicleFlipped` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIFindAvailableVehicle.c` | `SCR_AIFindAvailableVehicle` | 9 | 10 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIFindFlippedVehicle.c` | `SCR_AIFindFlippedVehicle` | 10 | 4 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIGetAllowedLookRange.c` | `SCR_AIGetAllowedLookRange` | 2 | 1 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIGetCarAvoidPosition.c` | `SCR_AIGetCarAvoidPosition` | 2 | 1 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIGetCompartmentEntityInComposition.c` | `SCR_AIGetCompartmentEntityInComposition` | 6 | 0 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIGetEmptyCompartment.c` | `SCR_AIGetEmptyCompartment` | 9 | 2 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIGetFailedNavlinkEntity.c` | `SCR_AIGetFailedNavlinkEntity` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIGetUsableVehicle.c` | `SCR_AIGetUsableVehicle` | 5 | 3 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AILeaveStaticVehicles.c` | `SCR_AILeaveStaticVehicles` | 16 | 9 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIOccupyDriversInUsedVehicles.c` | `SCR_AIOccupyDriversInUsedVehicles` | 17 | 12 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIOccupyMovableVehicles.c` | `SCR_AIOccupyMovableVehicles` | 16 | 11 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AIRemoveStuckVehicle.c` | `SCR_AIRemoveStuckVehicle` | 5 | 2 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AISelectDoorOperatorAgent.c` | `SCR_AISelectDoorOperatorAgent` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AISetCarHandBrake.c` | `SCR_AISetCarHandBrake` | 4 | 1 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AISetCompartmentAccessible.c` | `SCR_AISetCompartmentAccessible` | 7 | 1 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_AISetVehicleLights.c` | `SCR_AISetVehicleLights` | 4 | 3 |
| `scripts/Game/AI/ScriptedNodes/Vehicles/SCR_DecoTestVehicleIsMoving.c` | `SCR_AIDecoTestVehicleIsMoving` | 1 | 2 |

## Waypoint nodes

| Script | Classes | Methods | Fields |
|---|---|---:|---:|
| `scripts/Game/AI/ScriptedNodes/Waypoints/SCR_AICallOnExecuteWaypointTree.c` | `SCR_AICallOnExecuteWaypointTree` | 4 | 1 |
| `scripts/Game/AI/ScriptedNodes/Waypoints/SCR_AICompleteWaypoint.c` | `SCR_AICompleteWaypoint` | 4 | 0 |
| `scripts/Game/AI/ScriptedNodes/Waypoints/SCR_AIDecoIsEnemyWithinRadius.c` | `SCR_AIDecoIsEnemyWithinRadius` | 7 | 0 |
| `scripts/Game/AI/ScriptedNodes/Waypoints/SCR_AIDecoIsWithinRadius.c` | `SCR_AIDecoIsWithinRadius` | 4 | 0 |
| `scripts/Game/AI/ScriptedNodes/Waypoints/SCR_AIGetAnimationScriptParameters.c` | `SCR_AIGetAnimationScriptParameters` | 7 | 1 |
| `scripts/Game/AI/ScriptedNodes/Waypoints/SCR_AIGetDefendWaypointParameters.c` | `SCR_AIGetDefendWaypointParameters` | 5 | 1 |
| `scripts/Game/AI/ScriptedNodes/Waypoints/SCR_AIGetEntityWaypointParameters.c` | `SCR_AIGetEntityWaypointParameters` | 4 | 0 |
| `scripts/Game/AI/ScriptedNodes/Waypoints/SCR_AIGetInNearestWaypointParameters.c` | `SCR_AIGetInNearestWaypointParameters` | 4 | 0 |
| `scripts/Game/AI/ScriptedNodes/Waypoints/SCR_AIGetSmartActionComponent.c` | `SCR_AIGetSmartActionComponent` | 5 | 0 |
| `scripts/Game/AI/ScriptedNodes/Waypoints/SCR_AIGetSmartActionsState.c` | `SCR_AIGetSmartActionsState` | 13 | 13 |
| `scripts/Game/AI/ScriptedNodes/Waypoints/SCR_AIGetTimedWaypointProperties.c` | `SCR_AIGetTimedWaypointParameters` | 5 | 0 |
| `scripts/Game/AI/ScriptedNodes/Waypoints/SCR_AIGetVehicleWaypointParameters.c` | `SCR_AIGetVehicleWaypointParameters` | 6 | 0 |
| `scripts/Game/AI/ScriptedNodes/Waypoints/SCR_AIGetWaypointParameters.c` | `SCR_AIGetWaypointParameters` | 3 | 1 |
| `scripts/Game/AI/ScriptedNodes/Waypoints/SCR_AIPlayAnimation.c` | `SCR_AIPlayAnimation` | 5 | 5 |
| `scripts/Game/AI/ScriptedNodes/Waypoints/SCR_AIRemoveVehicleFromGetInActivity.c` | `SCR_AIRemoveVehicleFromGetInActivity` | 4 | 0 |
| `scripts/Game/AI/ScriptedNodes/Waypoints/SCR_AIRemoveVehicleFromGroup.c` | `SCR_AIRemoveVehicleFromGroup` | 5 | 1 |
| `scripts/Game/AI/ScriptedNodes/Waypoints/SCR_AISetDefendWaypointParameters.c` | `SCR_AISetDefendWaypointParameters` | 6 | 3 |

## Weapon nodes

| Script | Classes | Methods | Fields |
|---|---|---:|---:|
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AICheckLowAmmo.c` | `SCR_AICheckLowAmmo` | 2 | 1 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AIConfigureArtilleryAmmo.c` | `SCR_AIConfigureArtilleryAmmo` | 2 | 0 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AIDecoBallisticPath.c` | `SCR_AIDecoBallisticPath` | 1 | 2 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AIDecoTargetWithinTurretAimingLimits.c` | `SCR_AIDecoTargetWithinTurretAimingLimits` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AIDecoTestIsReloading.c` | `SCR_AIDecoTestIsReloading` | 1 | 1 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AIDecoWeaponUnobstructed.c` | `SCR_AIDecoWeaponUnobstructed` | 3 | 3 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AIDropWeapon.c` | `SCR_AIDropWeapon` | 4 | 4 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AIEvaluateExpectedWeapon.c` | `SCR_AIEvaluateExpectedWeapon` | 2 | 1 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AIEvaluateSuppressionWeapon.c` | `SCR_AIEvaluateSuppressionWeapon` | 2 | 1 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AIGetArtilleryAimDistanceCompensation.c` | `SCR_AIGetArtilleryAimDistanceCompensation` | 4 | 0 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AIGetCombatComponentWeaponProperties.c` | `SCR_AIGetCombatComponentWeaponProperties` | 4 | 1 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AIGetMagazineWell.c` | `SCR_AIGetMagazineWell` | 5 | 2 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AIGetMuzzleMagazineWell.c` | `SCR_AIGetMuzzleMagazineWell` | 2 | 0 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AIGetWeaponOfType.c` | `SCR_AIGetWeaponOfType` | 3 | 2 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AIInspectWeapon.c` | `SCR_AIInspectWeapon` | 5 | 4 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AISetBipod.c` | `SCR_AISetBipod` | 1 | 1 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AIShootStaticArtillery.c` | `SCR_AIShootStaticArtillery` | 3 | 0 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AISwitchMagazine.c` | `SCR_AISwitchMagazine` | 1 | 2 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AISwitchMuzzle.c` | `SCR_AISwitchMuzzle` | 1 | 0 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AISwitchWeapon.c` | `SCR_AISwitchWeapon`, `SCR_AISwitchWeaponMovedCallback` | 6 | 4 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AIWaitForNewCombatComponentWeapon.c` | `SCR_AIWaitForNewCombatComponentWeapon` | 5 | 5 |
| `scripts/Game/AI/ScriptedNodes/Weapons/SCR_AIWeaponHandlingBase.c` | `SCR_AIWeaponHandlingBase` | 2 | 5 |

## Additional AI-relevant vanilla scripts outside core prefixes

These files sit outside the configured core AI path prefixes but declare AI classes or reference at least three indexed AI classes. Their category describes their actual subsystem and may therefore still be `Engine API`.

| Script | Category | AI declarations | AI references |
|---|---|---:|---:|
| `scripts/Game/Building/SCR_CampaignBuildingProviderComponent.c` | AI integration | 0 | 3 |
| `scripts/Game/Campaign/SCR_CampaignMilitaryBaseManager.c` | AI integration | 0 | 5 |
| `scripts/Game/Character/Commands/SCR_LoiterCustomAnimData.c` | AI integration | 1 | 2 |
| `scripts/Game/Character/SCR_CharacterControllerComponent.c` | AI integration | 0 | 3 |
| `scripts/Game/Commanding/Commands/SCR_ArtilleryWaypointCommandHandler.c` | AI integration | 0 | 3 |
| `scripts/Game/Commanding/Commands/SCR_CharacterEntityWaypointGroupCommand.c` | AI integration | 0 | 3 |
| `scripts/Game/Commanding/Commands/SCR_ContextGetInGroupCommand.c` | AI integration | 0 | 4 |
| `scripts/Game/Commanding/Commands/SCR_FollowGroupCommand.c` | AI integration | 0 | 5 |
| `scripts/Game/Commanding/Commands/SCR_LookAtGroupCommand.c` | AI integration | 0 | 3 |
| `scripts/Game/Commanding/Commands/SCR_PatrolGroupCommand.c` | AI integration | 0 | 4 |
| `scripts/Game/Commanding/Commands/SCR_RecruitAIGroupCommand.c` | AI integration | 1 | 2 |
| `scripts/Game/Commanding/Commands/SCR_RemoveAIGroupCommand.c` | AI integration | 1 | 2 |
| `scripts/Game/Commanding/Commands/SCR_SetCombatModeGroupCommand.c` | AI integration | 0 | 4 |
| `scripts/Game/Commanding/Commands/SCR_WaypointGroupCommand.c` | AI integration | 0 | 6 |
| `scripts/Game/Commanding/SCR_CommandingManagerComponent.c` | AI integration | 0 | 4 |
| `scripts/Game/Components/Locations/SCR_AmbientPatrolSpawnPointComponent.c` | AI integration | 0 | 6 |
| `scripts/Game/Components/Locations/SCR_CampaignMilitaryBaseComponent.c` | AI integration | 0 | 4 |
| `scripts/Game/Components/Spawner/CatalogSpawner/SCR_CatalogEntitySpawnerComponent.c` | AI integration | 0 | 7 |
| `scripts/Game/Components/Spawner/CatalogSpawner/SCR_DefenderSpawnerComponent.c` | AI integration | 0 | 13 |
| `scripts/Game/Components/Spawner/CatalogSpawner/SCR_SpawnerAIGroupManager.c` | AI integration | 2 | 3 |
| `scripts/Game/DataCollection/AnalyticsDataCollectionModules/SCR_AnalyticsDataCollectionAiGroupCostModule.c` | AI integration | 1 | 2 |
| `scripts/Game/DataCollection/AnalyticsDataCollectionModules/SCR_AnalyticsDataCollectionTransferSuppliesModule.c` | AI integration | 0 | 5 |
| `scripts/Game/Editor/Components/EditableEntity/SCR_EditableCharacterComponent.c` | AI integration | 0 | 7 |
| `scripts/Game/Editor/Components/EditableEntity/SCR_EditableEntityComponent.c` | AI integration | 0 | 3 |
| `scripts/Game/Editor/Components/EditableEntity/SCR_EditableGroupComponent.c` | AI integration | 0 | 6 |
| `scripts/Game/Editor/Components/EditableEntity/SCR_EditableWaypointComponent.c` | AI integration | 0 | 4 |
| `scripts/Game/Editor/Components/Editor/SCR_DebugEditorComponent.c` | AI integration | 0 | 4 |
| `scripts/Game/Editor/Containers/Attributes/SCR_AIFormationEditorAttribute.c` | AI integration | 1 | 4 |
| `scripts/Game/Editor/Containers/Attributes/SCR_AIGroupCombatModeAttribute.c` | AI integration | 1 | 2 |
| `scripts/Game/Editor/Containers/Attributes/SCR_AIGroupFactionEditorAttribute.c` | AI integration | 1 | 2 |
| `scripts/Game/Editor/Containers/Attributes/SCR_AIMovementSpeedEditorAttribute.c` | AI integration | 1 | 2 |
| `scripts/Game/Editor/Containers/Attributes/SCR_AISkillEditorAttribute.c` | AI integration | 1 | 4 |
| `scripts/Game/Editor/Containers/Attributes/SCR_AIStanceEditorAttribute.c` | AI integration | 1 | 2 |
| `scripts/Game/Editor/Containers/Attributes/SCR_AIWaypointArtillerySupportAmmoTypeAttribute.c` | AI integration | 1 | 2 |
| `scripts/Game/Editor/Containers/Attributes/SCR_AIWaypointArtillerySupportShotCountAttribute.c` | AI integration | 1 | 2 |
| `scripts/Game/Editor/Containers/EditableEntityFilters/SCR_ControlModeEditableEntityFilter.c` | AI integration | 0 | 3 |
| `scripts/Game/Editor/Containers/UIInfo/SCR_AIGroupUIInfo.c` | AI integration | 1 | 1 |
| `scripts/Game/Editor/UI/Components/Tooltips/Tooltips/Details/SCR_AIStateTooltipDetail.c` | AI integration | 1 | 2 |
| `scripts/Game/Effects/ParticleEmitter/VehicleBody/BTRBodyDustTrail.c` | AI integration | 2 | 2 |
| `scripts/Game/Entities/SCR_AIGroup.c` | AI integration | 2 | 22 |
| `scripts/Game/Entities/SCR_AirstrikePrototype.c` | AI integration | 2 | 2 |
| `scripts/Game/GameMode/Components/SCR_SeizingComponent.c` | AI integration | 0 | 3 |
| `scripts/Game/GameMode/SCR_GameModeCleanSweep.c` | AI integration | 0 | 3 |
| `scripts/Game/GameMode/SCR_GameModeLastStand.c` | AI integration | 0 | 3 |
| `scripts/Game/GameMode/Statistics/SCR_GameModeStatistics.c` | AI integration | 1 | 6 |
| `scripts/Game/GameMode/Tutorial/Stages/Commanding/SCR_Tutorial_SquadLeadership_END.c` | AI integration | 0 | 3 |
| `scripts/Game/GameMode/Tutorial/Stages/Commanding/SCR_Tutorial_SquadLeadership_ORDER_DEFEND.c` | AI integration | 0 | 3 |
| `scripts/Game/GameMode/Tutorial/Stages/Commanding/SCR_Tutorial_SquadLeadership_ORDER_MOVE.c` | AI integration | 0 | 3 |
| `scripts/Game/GameMode/Tutorial/Stages/Commanding/SCR_Tutorial_SquadLeadership_ORDER_MOVE_2.c` | AI integration | 0 | 3 |
| `scripts/Game/GameMode/Tutorial/Stages/Commanding/SCR_Tutorial_SquadLeadership_ORDER_SUPPRESS.c` | AI integration | 0 | 3 |
| `scripts/Game/generated/AIKnowledgeComponent.c` | Engine API | 2 | 2 |
| `scripts/Game/generated/Character/CharacterHeadAimingComponent.c` | AI integration | 2 | 5 |
| `scripts/Game/generated/Components/AIAnimalManagerComponent.c` | AI integration | 2 | 4 |
| `scripts/Game/generated/Components/AIBirdManagerComponent.c` | AI integration | 2 | 4 |
| `scripts/Game/generated/Components/AimingComponent.c` | AI integration | 1 | 1 |
| `scripts/Game/generated/Components/AimingComponentClass.c` | AI integration | 1 | 1 |
| `scripts/Game/generated/Components/CharacterAimingComponent.c` | AI integration | 1 | 2 |
| `scripts/Game/generated/Components/CharacterAimingComponentClass.c` | AI integration | 1 | 2 |
| `scripts/Game/generated/Components/CharacterControllerComponent.c` | AI integration | 0 | 3 |
| `scripts/Game/generated/Components/PerceptionComponent.c` | AI integration | 2 | 5 |
| `scripts/Game/generated/InventorySystem/AimingModifierAttributes.c` | AI integration | 1 | 1 |
| `scripts/Game/generated/Perception/PerceptionManager.c` | AI integration | 2 | 2 |
| `scripts/Game/generated/System/AIAmbientLightProbeSystem.c` | AI integration | 1 | 1 |
| `scripts/Game/generated/System/AIFlockUpdateSystem.c` | AI integration | 1 | 1 |
| `scripts/Game/generated/System/AIObstacleAvoidanceSystem.c` | AI integration | 1 | 1 |
| `scripts/Game/generated/System/AISmartActionSystem.c` | AI integration | 1 | 2 |
| `scripts/Game/generated/System/AIVehicleKnowledgeSystem.c` | AI integration | 1 | 1 |
| `scripts/Game/generated/System/PerceptionSystem.c` | AI integration | 1 | 1 |
| `scripts/Game/generated/Systems/Persistence/Serializers/AICarMovementComponentSerializer.c` | AI integration | 1 | 1 |
| `scripts/Game/generated/Systems/Persistence/Serializers/PerceptionComponentSerializer.c` | AI integration | 1 | 1 |
| `scripts/Game/generated/Turrets/TurretComponent.c` | AI integration | 1 | 2 |
| `scripts/Game/generated/Turrets/TurretComponentClass.c` | AI integration | 1 | 2 |
| `scripts/Game/generated/UI/HUD/SelectionMenu/AIMessageSelectionMenuEntry.c` | AI integration | 1 | 2 |
| `scripts/Game/generated/Vehicle/AirplaneControllerComponent.c` | AI integration | 1 | 1 |
| `scripts/Game/generated/Vehicle/AirplaneControllerComponentClass.c` | AI integration | 1 | 1 |
| `scripts/Game/generated/WorldSystems/AICenterOfMassSystem.c` | AI integration | 1 | 1 |
| `scripts/Game/generated/WorldSystems/BehaviorTreeSystem.c` | AI integration | 1 | 1 |
| `scripts/Game/generated/WorldSystems/NavmeshSystem.c` | AI integration | 1 | 1 |
| `scripts/Game/Global/SCR_ControllerSettings.c` | AI integration | 1 | 1 |
| `scripts/Game/Identity/SCR_ExtendedCharacterIdentityComponent.c` | AI integration | 0 | 3 |
| `scripts/Game/Player/SCR_PlayerController.c` | AI integration | 0 | 4 |
| `scripts/Game/Plugins/Persistence/System/Serializers/Components/AI/AIControlComponentSerializer.c` | AI integration | 1 | 6 |
| `scripts/Game/Plugins/Persistence/System/Serializers/Components/AI/AIFormationComponentSerializer.c` | AI integration | 1 | 2 |
| `scripts/Game/Plugins/Persistence/System/Serializers/Components/AI/SCR_AICombatComponentSerializer.c` | AI integration | 1 | 2 |
| `scripts/Game/Plugins/Persistence/System/Serializers/Components/AI/SCR_AIGroupUtilityComponentSerializer.c` | AI integration | 1 | 2 |
| `scripts/Game/Plugins/Persistence/System/Serializers/Components/GameMode/Conflict/SCR_AmbientPatrolSpawnPointComponentSerializer.c` | AI integration | 0 | 3 |
| `scripts/Game/Plugins/Persistence/System/Serializers/Entities/AIWaypointCycleSerializer.c` | AI integration | 1 | 3 |
| `scripts/Game/Plugins/Persistence/System/Serializers/Entities/SCR_AIGroupSerializer.c` | AI integration | 1 | 6 |
| `scripts/Game/Plugins/Persistence/System/Serializers/Entities/SCR_AIWaypointArtillerySupportSerializer.c` | AI integration | 1 | 2 |
| `scripts/Game/ScenarioFramework/Actions/SCR_ScenarioFrameworkActionQRFDispacher.c` | AI integration | 0 | 4 |
| `scripts/Game/ScenarioFramework/Actions/SCR_ScenarioFrameworkAIActionSetRadioFrequency.c` | AI integration | 1 | 2 |
| `scripts/Game/ScenarioFramework/Components/SCR_ScenarioFrameworkSlotAI.c` | AI integration | 0 | 9 |
| `scripts/Game/ScenarioFramework/Components/SCR_ScenarioFrameworkSlotTaskAI.c` | AI integration | 0 | 9 |
| `scripts/Game/ScenarioFramework/Waypoints/SCR_ScenarioFrameworkWaypoint.c` | AI integration | 1 | 12 |
| `scripts/Game/ScenarioFramework/Waypoints/SCR_ScenarioFrameworkWaypointAnimation.c` | AI integration | 0 | 4 |
| `scripts/Game/ScenarioFramework/Waypoints/SCR_ScenarioFrameworkWaypointCaptureRelay.c` | AI integration | 1 | 2 |
| `scripts/Game/ScenarioFramework/Waypoints/SCR_ScenarioFrameworkWaypointObservationPost.c` | AI integration | 1 | 2 |
| `scripts/Game/ScenarioFramework/Waypoints/SCR_ScenarioFrameworkWaypointOpenGate.c` | AI integration | 1 | 2 |
| `scripts/Game/ScenarioFramework/Waypoints/SCR_ScenarioFrameworkWaypointUserAction.c` | AI integration | 1 | 2 |
| `scripts/Game/SuppliesTransportSystem/SCR_TransportUnitComponent.c` | AI integration | 0 | 9 |
| `scripts/Game/Systems/SCR_AIEnemyMarkingSystem.c` | AI integration | 1 | 4 |
| `scripts/Game/Systems/SCR_AISmartActionSystem.c` | AI integration | 1 | 3 |
| `scripts/Game/Tasks/Campaign/SCR_AttackTaskEntity.c` | AI integration | 0 | 3 |
| `scripts/Game/Tasks/Campaign/SCR_HoldCampaignMilitaryBaseTaskEntity.c` | AI integration | 0 | 3 |
| `scripts/Game/Tasks/Executors/SCR_TaskExecutorEntity.c` | AI integration | 0 | 3 |
| `scripts/Game/TaskSolver/GroupCondition/SCR_AIGroupAutonomyCheck.c` | AI integration | 1 | 4 |
| `scripts/Game/TaskSolver/GroupCondition/SCR_AIGroupConditionCheck.c` | AI integration | 1 | 2 |
| `scripts/Game/TaskSolver/GroupCondition/SCR_AIGroupConditionManager.c` | AI integration | 1 | 3 |
| `scripts/Game/TaskSolver/GroupCondition/SCR_AIGroupSubordinationCheck.c` | AI integration | 1 | 3 |
| `scripts/Game/TaskSolver/SCR_ResupplyTaskSolver.c` | AI integration | 0 | 14 |
| `scripts/Game/TaskSolver/VehicleCondition/SCR_VehiclePilotVacancyCheck.c` | AI integration | 0 | 3 |
| `scripts/Game/UI/Debug/SCR_AIDebugInfoComponent.c` | AI integration | 1 | 8 |
| `scripts/Game/UI/Debug/SCR_AIMessageVisualization.c` | AI integration | 1 | 1 |
| `scripts/Game/UI/HUD/SelectionMenu/Entries/SCR_AIMessageSelectionMenuEntry.c` | AI integration | 1 | 4 |
| `scripts/Game/UserActions/SCR_UnflipVehicleAction.c` | AI integration | 0 | 4 |
| `scripts/GameCode/Character/SCR_ChimeraCharacter.c` | AI integration | 0 | 4 |
| `scripts/GameCode/Components/SCR_MortarMuzzleComponent.c` | AI integration | 0 | 4 |
| `scripts/GameCode/Vehicle/BaseCompartmentSlot.c` | AI integration | 0 | 3 |
| `scripts/GameLib/attributes.c` | AI integration | 3 | 3 |
| `scripts/WorkbenchGame/ResourceManager/SCR_ValidateBehaviorTreesPlugin.c` | AI integration | 1 | 1 |
| `scripts/WorkbenchGame/ScriptEditor/SCR_AiScriptGeneratorPlugin.c` | AI integration | 9 | 13 |
| `scripts/WorkbenchGame/WorldEditor/Update/1.0.0-1.1.0/SCR_ScenarioFrameworkUpdatePlugin.c` | AI integration | 0 | 4 |
