# AI System — deep-dive

> How NPCs think and act: an **AI world** ticks **behavior trees** on **AI agents** (the "brain"), which
> **control** a character/vehicle entity that carries **perception, knowledge, movement, and combat**
> components. Behavior is authored as `.bt` trees and mapped from **goals** to trees.

**Importance:** Very Important · **Modding complexity:** Expert · **Status:** ✅ complete
**Usage in 1.9.0.42 (prefabs that have it, inherited included):** `AIPathfindingComponent` **513**, `SCR_AISmartActionComponent`
**434**, `PerceptionComponent` **375**, `SCR_AICombatComponent` **375**, `AICharacterMovementComponent`
**375**, `AIKnowledgeComponent` **240**, `AIChimeraBehaviorTreeComponent` **137**. 116 `.bt` files.
**Verified from:** extracted `SCR_ChimeraAIAgentFull.et`, class hierarchy, BIKI *Behavior Editor*.

---

## 1. The four-part split

```
ChimeraAIWorld (navmesh + agents)  ── BehaviorTreeSystem (WorldSystem) ticks the trees
        │
   AI agent  (SCR_ChimeraAIAgent, "the brain")
        │  controls via
   ChimeraAIControlComponent  →  the CONTROLLED entity (character / vehicle)
                                    carries: PerceptionComponent, AIKnowledgeComponent,
                                    AICharacterMovementComponent / AICarMovementComponent,
                                    AICharacterAimingComponent, SCR_AICombatComponent
```

- `AIWorld <- GenericEntity` / `ChimeraAIWorld` — holds the navmesh and all agents. Placed in a world
  as `Prefabs/AI/SCR_AIWorld.et` (required for AI; see Scenario Framework).
- `BehaviorTreeSystem <- WorldSystem` — evaluates behavior trees each tick.
- `AIAgent <- GenericController` / `ChimeraAIAgent <- AIAgent` — the brain (one per NPC or group).
- `AIControlComponent` / `ChimeraAIControlComponent` — binds the agent to the body it drives;
  `ChimeraAIVehicleControlComponent` for a vehicle.
- `AIGroup` / `ChimeraAIGroup` — squads (a group is itself an agent with member agents).

## 2. The AI agent (real, `SCR_ChimeraAIAgentFull.et`)

The agent prefab carries:
- **`AIChimeraBehaviorTreeComponent`** — runs the behavior tree.
- **`AIFormationComponent`** — squad formation.
- **`AIPathfindingComponent`** — navmesh pathing.
- **`AISmartActionUserComponent`** — lets the agent use world smart actions (cover, ladders, doors…).
- **`SCR_AIConfigComponent`** — the config, which maps **goal reactions** to behavior trees, e.g.
  `SCR_AIGoalReaction_MoveInFormation { m_eType MOVE_IN_FORMATION }`, and
  `m_sBehaviorTree "AI/BehaviorTrees/Chimera/Soldier/Attack_Throwable.bt"`.
- **`SCR_AIWeaponTypeHandlingConfig`** — how the AI handles each weapon type.

## 3. Behavior trees (`.bt`)

Behavior is authored as **behavior-tree files** (`.bt`, **116** in vanilla) in the official **Behavior
Editor** (BIKI). Organised under `AI/BehaviorTrees/`:
- `Chimera/Soldier/` — individual soldier behaviors (Attack, throwables, …).
- `Chimera/Group/` — group activities: `ActivityDefend`, `ActivityFollow`, `ActivityGetIn/GetOut`,
  `ActivityHeal`, `ActivityIdle`, `ActivityMove`.
- `Animals/` — animal behaviors (e.g. `AnimalReactToDanger`).

Tree nodes (script side): `BehaviorTree <- ScriptAndConfig`; tasks `AITask`/`AITaskScripted`; decorators
`Decorator`/`DecoratorScripted`/`DecoratorTestScripted`; actions `AIActionBase`,
`SCR_AIBehaviorBase <- SCR_AIActionBase`. (Turret example: `SCR_AIFindTurrets <- AITaskScripted`,
`SCR_AIDecoTestIsInTurret <- DecoratorTestScripted`.)

## 4. Goals & reactions

The AI reasons in **goals**; a goal-reaction maps a goal to behavior. The full agent
prefab lists 24 of them, 131 prefabs inherit the list. Examples:
`SCR_AIGoalReaction_Attack`, `_Defend`, `_Follow`, `_Heal`, `_GetInVehicle`, `_GetOutVehicle`, `_Animate`,
`_Cancel`, `_MoveInFormation`, and new in 1.9 `_UnflipVehicle`. Each points at the `.bt` that carries it out.

## 5. Perception, knowledge, movement, combat

On the controlled entity:
- **`PerceptionComponent` (375×)** — senses (sight/sound) targets.
- **`AIKnowledgeComponent` (240×)** — remembers what was perceived (target memory).
- **Movement:** `AICharacterMovementComponent` (375×) / `AICarMovementComponent` (209×) +
  `AIPathfindingComponent` (513×, navmesh).
- **Aiming:** `AICharacterAimingComponent` / `AICharacterHeadAimingComponent` (375×).
- **Combat:** `SCR_AICombatComponent` (375×) + `AICombatPropertiesComponent` (126×) — engagement logic.
- **Vehicles:** `SCR_AIVehicleUsageComponent` (261×) lets AI use vehicles/turrets.

## 6. Smart actions

`SCR_AISmartActionComponent` (434×) marks **world smart objects/positions** the AI can use (cover
points, ladders, doors, seats); the agent's `AISmartActionUserComponent` consumes them. This decouples
"what can be done here" (world) from "who does it" (agent).

## 7. Typical modding workflow

- Place `SCR_AIWorld.et` in the world (navmesh generates over the terrain/obstacles).
- Spawn characters with an AI agent (`ChimeraAIAgentFull.et`) via a spawn/group system.
- Author or modify behavior in the **Behavior Editor** (`.bt`), and map goals→trees in
  `SCR_AIConfigComponent`.
- Add smart-action components to the world for context behaviors.

## 8. Relationships & sources

- **Cross-refs:** [17_AI](README.md), [16_Characters](../16_Characters/CharacterCore.md) (AI drives a
  character), [14_Vehicles](../14_Vehicles/README.md) (AI driving), [15_Weapons](../15_Weapons/Turrets.md)
  (AI turrets), [23_GameplayFramework](../23_GameplayFramework/README.md) (spawning/groups),
  [09_Terrain](../09_Terrain/README.md) (navmesh), [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
- **Sources:** extracted `SCR_ChimeraAIAgentFull.et`, `AI/BehaviorTrees/**.bt` (local reference); public
  Script API `AIAgent`/`AIControlComponent`/`PerceptionComponent`; BIKI *Behavior Editor*.
