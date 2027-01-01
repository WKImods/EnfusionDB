# 12 — Models

> The geometry: `.xob` compiled models carrying mesh **LODs**, **colliders**, **memory points**
> and material bindings. Everything visible in the world is an `.xob`. Vanilla 1.9.0.42 ships 15,903.

> **See also:** [Rendering Pipeline deep-dive](../10_Materials/RenderingPipeline.md) — Models→Materials→
> Textures→Surfaces, with collider prefixes (`UBX_/UCX_/…`), FireGeo, LODs, skeleton/memory points, FBX import.
>
> **Subpage:** [Bone & Memory-Point Evidence System](BoneMemorySystem.md) — how the index correlates `.et`
> prefab properties with linked compiled `.xob` skeletons/memory points (evidence levels, `.et`↔`.xob` edges).

> **Practice page:** [Clothing Models and LODs](ClothingModelsAndLODs.md): worn and ground models, LOD
> factors, colliders, quirks of vanilla helmets and boots.

**Importance:** Important · **Modding complexity:** Advanced · **Learning difficulty:** Medium-High
**Performance impact:** high (polys, LODs, draw calls) · **Depends on:** [10 Materials](../10_Materials/),
[13 Animation](../13_Animation/) · **Used by:** [03 Prefabs](../03_Prefabs/) via `MeshObject`.

---

## What it is
A **model** (`.xob`) is a compiled 3D asset: one or more mesh **LODs**, **collision/fire geometry**,
named **memory points**, per-section **material** bindings, and (for animated assets) a **skeleton
binding**. Prefabs attach it via a `MeshObject` component (`Object "{GUID}….xob"`).

## Why it exists
- Deliver render-ready geometry with LODs and collision baked in for the engine.
- Provide the **named points** components use to attach behaviour to geometry (muzzle, eye, slots…).

## How it works

### `.xob` (compiled)
`.xob` is a **compiled** file of the engine — you don't author it directly. You model in Blender, export **FBX** via the
**Enfusion Blender Tools**, and Workbench compiles it to `.xob` on import. Keep the source FBX: it is the only file you can edit.

### LODs & geometry layers (by name prefix on import)
- **LOD0…LODn** — decreasing detail by distance.
- **FireGeometry** — the mesh bullets/penetration test against (kept simple).
- **ViewGeometry / ShadowVolume** — occlusion/AI-view and shadow proxies.

### Colliders
- **`UCX_…`** — convex hulls (fast physics collision).
- **`UTM_…`** — triangle-mesh / usage-tagged collision (`usage` property, e.g. `WeaponFire`).
- Physics collision is separate from **FireGeometry** — a crate can be blocked physically yet let
  bullets through specific parts.

### Memory points (the wiring anchors)
Named points/empties baked into the model that components reference by **`PivotID`**:
- Weapons: `eye` (sight/aim), `barrel_chamber`, `barrel_muzzle`, `w_bolt`/`w_trigger` (animated
  parts), `slot_barrel_muzzle`/`slot_optics`/… (attachment slots), `snap_hand_left/right` (IK grips).
- These bind, e.g., the `MuzzleComponent` flash to `barrel_muzzle`, the `SightsComponent` to `eye`
  ([03 Prefabs](../03_Prefabs/) shows Rifle_Base doing exactly this).

### Skeleton binding (animated models)
Skinned models bind to a skeleton so [13 Animation](../13_Animation/) can drive them: character
biped, weapon `w_` bones, vehicle `v_` bones. Static models have no skeleton.

### Materials
Mesh sections reference materials ([10 Materials](../10_Materials/)) by **gamemat naming** — the
section's material slot resolves to an `.emat` (+ its `.gamemat` physical surface).

## Where it lives
`Assets/<domain>/.../*.xob` (models beside their `Data/*.emat` + `*.edds`). E.g.
`Assets/Weapons/Rifles/M16A2/M16A2_body.xob` is the model behind `Rifle_Base.et`.

## Typical modding workflow
1. Model in Blender with correct **orientation (Y+ front)** and BI naming (LOD/UCX/UTM/FireGeo prefixes).
2. Add memory points (empties) for the anchors your components need (muzzle, eye, slots, snap points).
3. Assign materials per section; set `usage` on collision meshes.
4. Export **FBX** (Enfusion Blender Tools) → import in Workbench → `.xob`.
5. Reference the `.xob` from a prefab's `MeshObject`; wire components to the memory points.

## Engine limitations / notes
- `.xob` is **compiled** — always keep the FBX source; you can't fully round-trip a model back out.
- Missing/misnamed memory points silently break component wiring (no muzzle flash, wrong grip).
- FireGeometry must exist and be sensible or hit-detection/penetration misbehaves.
- LOD budgets and collider complexity drive performance; keep FireGeo/UCX lightweight.

## Can it be safely modified? / Inheritance preferred?
Ship your **own** `.xob` (models aren't inherited — they're referenced). Reuse vanilla models by
referencing their GUID from your prefab if you don't need custom geometry.

## Real vanilla example
`M16A2_body.xob` — the mesh for `Rifle_Base.et`: its `eye`, `barrel_muzzle`, `w_bolt`,
`slot_optics` memory points are what the rifle's `SightsComponent`, `MuzzleComponent` and
attachment slots bind to; its `w_` bones are driven by the weapon animation graph.

---
_Sources: `Rifle_Base.et` model/memory-point references; AR model-import conventions._
