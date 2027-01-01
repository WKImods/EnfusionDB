# Vanilla Arma Reforger AI — System Architecture Memory

Game version: `1.9.0.42`  
Generated: `2027-01-01T06:59:48.697431+00:00`  
Scope: **official vanilla only**. This memory is derived from the local verified game extraction and semantic indexes. It contains inventories, relationships and signatures—not copied third-party code.

## Audited corpus

- AI classes: **1059**
- AI script files: **672**
- External vanilla integration files: **122**
- AI components: **45**
- AI-relevant prefabs: **992**
- Behaviour trees: **116**
- Prefab resource references: **9703**

## Layered runtime model

1. **Engine AI API** — generated native-facing classes provide agents, groups, behaviour-tree nodes, navigation, perception, aiming, movement, weapon and vehicle interfaces.
2. **World/navigation layer** — `SCR_AIWorld`, navmesh world components, `.nmn` resources and custom links define traversable space and world-level AI services.
3. **Agent/control layer** — character entities remain normal character prefabs; AI control, combat and movement components attach autonomous control.
4. **Decision layer** — `.bt` resources compose native and scripted BT nodes. Typed variables and messages move state between nodes.
5. **Activity/action layer** — scripted activities score goals and schedule actions for combat, movement, cover, inventory and interaction.
6. **Perception/reaction layer** — danger events, target knowledge, threat evaluation and reaction logic feed decision state.
7. **Movement/aiming layer** — pathfinding, locomotion, stance, aiming and weapon handling convert decisions into character input.
8. **Group/order layer** — groups, leaders, waypoints and orders coordinate agents and share tactical intent.
9. **World affordances** — smart actions, cover points, turrets, doors, ladders and other interaction points expose usable opportunities.
10. **Gameplay integration** — Scenario Framework, Game Master, campaign, tasks, vehicles and tutorials create/configure AI and issue orders.
11. **Networking authority** — AI simulation is server-authoritative; clients receive replicated entity/animation/gameplay results rather than independently deciding behaviour.

## System dependency flow

`World + navmesh + affordances → agent perception → behaviour tree / activity selection → group/order constraints → movement/aim/weapon/vehicle actions → character and animation systems → replicated result`

## Practical invariants

- A valid character prefab alone is not autonomous; it needs the correct AI controller/agent stack.
- A behaviour tree alone cannot move an agent without valid navmesh, movement capability and reachable links.
- Group orders and waypoint logic sit above individual movement and combat execution.
- Smart actions and cover are data/geometry contracts; missing pivots, links or registrations cause apparently irrational behaviour.
- Weapon and vehicle AI depend on the same item/turret/vehicle components used by players plus AI-facing adapters and scripted nodes.
- Server cost scales with agent count, perception queries, BT/activity frequency and pathfinding complexity.

## Modding guidance

- Prefer inheritance and composition from the nearest vanilla AI prefab.
- Reuse vanilla BT structures and add narrowly scoped scripted nodes or activities.
- Treat navmesh, custom links, memory points and smart-action registration as required content, not optional polish.
- Test dedicated-server authority, low/high agent counts, blocked paths, missing targets, destroyed vehicles, empty magazines and interrupted interactions.
- Never copy community AI frameworks into this vanilla knowledge core.

## Companion files

- `AI_VANILLA_INDEX.json` — machine-readable complete inventory
- `AI_CLASS_CATALOG.md` — class and script inventory with hierarchy/signature counts
- `AI_COMPONENT_PREFAB_MAP.md` — components and observed prefab usage
- `AI_BEHAVIOR_TREE_CATALOG.md` — all vanilla `.bt` resources and class references
- `AI_VALIDATION_REPORT.md` — reproducibility and consistency checks
