# 13 — Animation

> Skeletal animation: clips (`.anm`) played through animation **graphs** (`.agr`, state machines)
> and **instances** (`.asi`), driving skeletons for characters, weapons and vehicles. Vanilla 1.9.0.42 ships
> 12,869 clips, 127 graphs, 237 instances.

> **Deep-dive subpage:** [Animation System](AnimationSystem.md) ✅ — clip→graph→instance pipeline driven
> by animation variables/signals; component families (character/vehicle/weapon/item); **procedural
> animation** (`ProcAnim`/`CarProcAnim`, track/wheel motion); rider **injection** (`AnimationAttachmentInfo`,
> `BindingName "Vehicle"`); IK; EBT/Animation-Editor authoring.

**Importance:** Important · **Modding complexity:** Expert · **Learning difficulty:** High
**Performance impact:** medium-high (per-skeleton eval, IK) · **Depends on:** [12 Models](../12_Models/),
[06 Scripts](../06_Scripts/) · **Wired via** animation components on [03 Prefabs](../03_Prefabs/).

---

## What it is
The system that deforms skeletons over time. Three resource kinds work together:
- **`.anm`** — an individual animation **clip** (a reload, a walk cycle, a bolt cycle).
- **`.agr`** — an animation **graph**: a state machine that decides which clips play/blend and how
  they transition, driven by variables/commands.
- **`.asi`** — an animation **instance / setup**: the compiled animation set a prefab references
  (e.g. a weapon's player + weapon animation set).

## Why it exists
- Separate **motion data** (clips) from **logic** (graph) so the same clips blend contextually
  (stance, speed, aim) without hand-coding transitions.
- Bind motion to gameplay (fire, reload, enter vehicle) through components + graph commands.

## How it works

### Skeletons
Animation drives a **skeleton**: the character biped, a weapon's `w_` bones (`w_bolt`, `w_trigger`,
`w_fire_mode`…), or a vehicle's `v_` bones. Bones come from the model ([12 Models](../12_Models/)).

### Graphs (`.agr`)
The state machine: nodes (states) play/blend clips; transitions fire on variables/commands
(speed, stance, "fire", "reload"). Characters run a full-body graph; weapons run a weapon graph
whose output is **injected** into the character graph under the binding name **`"Weapon"`**. Vanilla
graphs live under `anims/…/workspaces/*.agr` (NPCs, animals, players).

### Instances (`.asi`) & clips (`.anm`)
A prefab references its animation **instance** (`.asi`); e.g. `Rifle_SVD_base.et` references
`SVD_weapon.asi` and `SVD_player.asi`, and its graph `SVD.agr`. The `.asi` pulls in the `.anm`
clips the graph needs.

### Procedural animation (`anims/proc`)
Aim offsets, additive sway, IK (hand-on-weapon, foot placement) layered on top of clip animation —
often via `ProcAnimComponent` and additive anims.

### Components that drive it (on prefabs)
- **`WeaponAnimationComponent`** — binds a weapon's `.agr` + `.asi`; needs Always-Active + Bind-With-
  Injection, injection binding name exactly `"Weapon"`.
- Character animation components run the body graph; item IK poses come from
  `SCR_WeaponAttachmentsStorageComponent → Item Animation Attributes → Animation IK Pose`.
- Weapon mechanics are simple bone anims: `w_trigger` (~25°), `w_bolt` (3-state), `w_fire_mode`.

## Authoring pipeline (official, Blender)
1. Rig on the **Reforger skeleton** in Blender (Rigify control rig; never alter the deform skeleton;
   no "Force Connect Children"/"Auto Bone Orientation").
2. Animate on the control rig; weapon → Copy-Transforms `RightHandProp`, magazine → `LeftHandProp`.
3. Export via **Enfusion Blender Tools** to `.txa` → compiled to `.anm`; use export **profiles**
   (IK pose 501/101/502; trigger/bolt/fire 721/724/726; idle 701).
4. Assemble states/transitions in the **Animation Editor** into an `.agr`; wire via the animation
   components; test with hot-reload.

## Where it lives
`anims/anm/` (clips + workspaces), `anims/proc/` (procedural), `anims/workspaces/` (graphs).
Prefabs reference `.asi`/`.agr` by GUID.

## Engine limitations / notes
- **Injection binding name must be exactly `"Weapon"`** or weapon anims won't drive the character.
- After duplicating an `.agr`, fix the `AnimSetTemplate` GUID (text-editor) or it collides.
- Pitfalls: empty `defaultFn`, turn off "Generate Default Profile" immediately, transition
  durations are floats, use **Post Eval** for time-based functions.
- Skeleton compatibility is strict — animate on the correct Reforger skeleton or retargeting breaks.
- IK/procedural layers cost per-skeleton CPU; budget for crowds.

## Can it be safely modified? / Inheritance preferred?
Author your **own** clips/graphs on the vanilla skeletons; reference vanilla `.asi`/`.agr` where you
don't need custom motion. This is Expert-level work — reuse before rebuilding.

## Real vanilla example
`Rifle_SVD_base.et` → graph `SVD.agr`, instances `SVD_weapon.asi` + `SVD_player.asi`, with `w_bolt`/
`w_trigger` mechanic anims — the full weapon-animation wiring the Prefab Builder surfaces as
"animation" resources for any rifle request.

---
_Sources: `anims/` tree; `Rifle_SVD_base.et` animation references; official Enfusion Blender Tools /
weapon-animation workflow. The contents of `.agr` and `.asi` files were read in an older game
version (July 2026), the export does not copy them._
