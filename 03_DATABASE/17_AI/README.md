# 17 — AI

> Non-player behaviour: characters controlled by **behaviour trees** and utility activities, moving
> on a **navmesh**, organised into groups, reacting to combat. Built on the same
> [character](../16_Characters/) framework as players.

> **Deep-dive subpage:** [AI System](AISystem.md) ✅ — world/agent/control/entity split; agent
> (`ChimeraAIAgentFull`: behavior-tree + formation + pathfinding + smart-action-user + config), goal→`.bt`
> mapping (116 behavior trees), perception+knowledge, movement/combat, smart actions. Verified:
> `AIPathfindingComponent` 513×, `PerceptionComponent`/`SCR_AICombatComponent` 375×.

**Importance:** Very Important · **Modding complexity:** Expert · **Learning difficulty:** High
**Performance impact:** high (per-agent think, pathfinding) · **Depends on:** [16 Characters](../16_Characters/),
[08 World Editor](../08_WorldEditor/) (navmesh) · **Vanilla:** `AI/`, `scripts/Game/AI`, `Prefabs/AI`.

---

## What it is
The AI system makes `SCR_ChimeraCharacter`s (and other agents) act on their own: perceive, decide
(behaviour tree + activities), move (navmesh pathfinding), fight, and coordinate in groups. It is a
control layer over the character framework, not a separate entity type.

## Why it exists
- Reuse the player character (composition, animation, inventory) and add autonomous control on top.
- Data-drive behaviour via **behaviour trees** and configs so designers tune AI without engine code.

## How it works

### Agents & control
- **`ChimeraAIControlComponent`** puts an AI in control of a character; **`AICombatPropertiesComponent`**,
  **`SCR_AICombatComponent`** drive combat; **`AICarMovementComponent`** drives vehicles.
- **`SCR_AISmartActionComponent` / …SentinelComponent** — "smart actions": world points/objects an AI
  can use (man a gun, take cover, use a ladder).
- The **`SCR_AIWorld`** entity + navmesh components host AI at the world level (`Prefabs/AI/`).

### Behaviour trees (`Bt*` / `BT*`)
Decision-making is a **behaviour tree**: nodes (`BTNode…`) composed into a tree, parameterised by
**`BtVariable…`** typed variables (bool/int/entity/vector/…). The tree ticks each agent, selecting
actions. Script side lives in `scripts/Game/AI/Behavior`.

### Activities & actions (`SCR_AIActivity…`, `SCR_AIAction…`)
Higher-level utility **activities** (patrol, attack, take-cover, smoke/illum features) and concrete
**actions/tasks** the tree/planner schedules. Organised under `scripts/Game/AI/` (Behavior,
Components, Movement, Reaction, Group, Covers, Events).

### Navmesh & movement
Movement uses the terrain **navmesh** (baked per world, `.nmn`; see the `NavmeshWorldComponent` on
`SCR_AIWorld`) plus custom links (`NavmeshCustomLinkComponent`, common on buildings — doors, ladders).
Pathfinding + steering move the agent along the mesh.

### Groups & coordination
Agents form **groups** (`Group/`) with shared orders/waypoints (`AIWaypoint` entities) for squad
behaviour.

## Typical modding workflow
1. Give a character the AI control + combat components (or inherit an AI character base).
2. Author/extend a **behaviour tree** and its variables for new behaviour; add activities/actions in script.
3. Place **smart-action** points and ensure the world has a baked **navmesh** (+ custom links for
   doors/ladders) so agents can path.
4. Use groups/waypoints for coordinated movement; test with the Game Master editor.

## Engine limitations / notes
- AI is **Expert-level** and performance-sensitive — per-agent think + pathfinding scales with count;
  budget carefully.
- No baked/valid **navmesh** → agents can't move; custom links are needed for non-ground traversal.
- Behaviour-tree/activity logic is deep; reuse vanilla trees before authoring new ones.
- Server-authoritative (AI runs on the server; results replicate).

## Can it be safely modified? / Inheritance preferred?
Extend via new behaviour-tree nodes/activities and `modded` overrides ([06 Scripts](../06_Scripts/));
inherit AI character bases. Don't fork vanilla AI prefabs/trees.

## Real vanilla example
`Prefabs/AI/SCR_AIWorld_Arland.et` wires `NavmeshWorldComponent`s (with `NavmeshFile` refs like
`LowResArland.nmn`) — the world-level AI/navmesh host; `ChimeraAIAgentFull.et` is a fully-wired AI
agent built on the character stack.

---
_Sources: `scripts/Game/AI` tree; `Prefabs/AI/SCR_AIWorld.et`; `02_INDEX\catalog.db` (AI components/classes)._

## Detailed audited memory

The inventory is stored in [`Memory/`](Memory/). `04_TOOLS/build_ai_memory.py` writes it from your own
extraction into `02_INDEX/ai_memory_output`, together with the machine-readable `AI_VANILLA_INDEX.json`, which is not
part of this repo:

- `AI_SYSTEM_ARCHITECTURE.md` — layered runtime architecture and invariants
- `AI_CLASS_CATALOG.md` — all selected vanilla AI scripts and class declarations
- `AI_COMPONENT_PREFAB_MAP.md` — observed component-to-prefab usage
- `AI_BEHAVIOR_TREE_CATALOG.md` — all 116 official `.bt` resources with SHA-256
- `AI_VALIDATION_REPORT.md` — 8/8 corpus and consistency checks

Counts for 1.9.0.42: **1,059 classes**, **672 AI script files**, **122 additional vanilla integration files**, **45 components**, **992 AI-relevant prefabs**, **116 behaviour trees**, and **9,703 prefab resource references**. The selection is exhaustive for the documented semantic rules, but native internals and runtime-added behavior still require Workbench verification.
