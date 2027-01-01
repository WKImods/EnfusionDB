# Scripting (EnforceScript) — deep-dive

> The language and class model under everything: EnforceScript (C#-like OOP) defines **components**,
> **entities**, **systems**, and **config-backed** classes; the Workbench exposes fields via
> **attributes**; and mods extend the game non-destructively with **`modded`**.

**Importance:** Critical · **Modding complexity:** Advanced→Expert · **Status:** ✅ complete
**Scale in 1.9.0.42:** **9,201** classes across **6,674** `.c` files; `sealed` **380**; `modded` **6**
(vanilla). **Verified from:** `catalog.db` `classes`, BIKI *Enforce Script Syntax* / *Scripting Modding*,
public Script API.

---

## 1. The language

EnforceScript is object-oriented and **syntactically close to C#** (`class X : Parent { … }`, methods,
attributes, generics-ish arrays/maps). Modifiers seen in vanilla: `sealed` (380, cannot be extended),
`private`/`protected`, `proto`/`native` (engine-backed), `modded`. Compile-time validated. Learn/execute
small snippets via the **Remote Console** without loading a world (BIKI *Scripting First Steps*).

## 2. Class families (most-subclassed roots)

| Base | Direct children | Role |
|---|---|---|
| `ScriptComponent` / `ScriptComponentClass` | 175 / 173 | the **two-class component** pattern |
| `Managed` | 204 | base for managed (engine-lifetime) objects |
| `ScriptedWidgetComponent` | 161 | UI widget logic |
| `AITaskScripted` | 165 | AI behavior-tree tasks |
| `ScriptAndConfig` | 160 | **config-backed** classes (hit zones, fire modes, BT nodes, cinematic tracks) |
| `GenericEntity` / `GenericEntityClass` | 141 / 138 | entity base |
| `SCR_AvailableActionCondition` | 109 | user-action conditions |
| `GameSystem` | 106 | per-frame game systems |
| `WorldSystem` | 24 | world-update-loop systems |

## 3. The two-class ScriptComponent pattern

The recurring pattern across the whole game: a component is declared as a **pair** — the runtime class
(`class Foo : ScriptComponent`) holding logic, and the registration class (`class FooClass :
ScriptComponentClass`) carrying static data / creation rules (`DependsOn`, `Requires`, `CannotCombine`).
This is why every component appears twice in the index (`…Component` + `…ComponentClass`).

## 4. Entities & systems

- **Entities:** `GenericEntity` (141) → game entities (`ChimeraCharacter`, `Vehicle`, `Turret`,
  `ParticleEffectEntity`, generators…). See [Entities](../04_Entities/README.md).
- **Systems:** `GameSystem` (106) + `WorldSystem` (24) run logic each tick, complementing entities — e.g.
  `BehaviorTreeSystem`, `ProcAnimSystem`, `NwkMovementProducerSystem`/`NwkMovementConsumerSystem`, `ParticleEffectsSystem`,
  `VehicleSimulationSystem`, `SCR_ScenarioFrameworkSystem`. One instance per world.

## 5. Config-backed classes (`ScriptAndConfig`)

160 classes derive from `ScriptAndConfig` — the backbone of the **config-composition** pattern seen
everywhere (fire modes, hit zones, suspensions, behavior-tree nodes, cinematic tracks): a script class
whose data lives in a reusable `.conf`, so behavior + tunable data are separated and shared.

## 6. Attributes (expose to Workbench)

Script fields are decorated so the Workbench edits them:
- `[Attribute(...)]` — an editable property (default, widget, tooltip, range).
- `[BaseContainerProps(configRoot: true)]` — makes a class a configurable container (`.conf` root).
- `[ComponentEditorProps(...)]` / `[EntityEditorProps(...)]` — editor metadata (category/description).
- `[RplProp]` / RPC attributes — replication (see [Networking](../20_Networking/Replication.md)).

## 7. `modded` — the mod mechanism

`modded class X { override … super(); }` extends/overrides an existing class **without editing the
original**. Vanilla uses it only **6×** (test helpers and examples) — because it exists **for mods** to hook the game. This is the
sanctioned, non-destructive extension path.

## 8. Where scripts live

Scripting happens in **Modules** declared in the project's `.gproj` (BIKI *Scripting Modding*), commonly
under `scripts/Game/…`. The **Script Editor** is the intended tool to read/write them; the public
**Script API** (Doxygen) documents the engine surface. (This DB's **ScriptViewer** shows vanilla `.c`
locally for reference — like the Script Editor — but never redistributes it.)

## 9. Events & lifecycle

Components/entities react via lifecycle events (`OnPostInit`, `EOnInit`, `EOnFrame`, …) enabled with
`SetEventMask`, and via `ScriptInvoker`/event handlers — see [Behavior/lifecycle](../04_Entities/README.md)
and the AI/event notes.

## 10. Relationships & sources

- **Cross-refs:** [06_Scripts](README.md), [05_Components](../05_Components/README.md),
  [04_Entities](../04_Entities/README.md), [07_Configs](../07_Configs/README.md), all system deep-dives
  (each is a component/config family), [OFFICIAL_SOURCES](../OFFICIAL_SOURCES.md).
- **Sources:** `catalog.db` `classes`; BIKI *Enforce Script Syntax*, *Scripting First Steps*, *Scripting
  Modding*, *From SQF to Enforce Script*; public Enfusion Script API.
