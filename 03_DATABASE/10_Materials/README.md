# 10 — Materials

> How surfaces look and physically behave: a `.emat` binds a **shader/material class** to
> **parameters** and **texture maps**, plus a `.gamemat` for physical surface properties. Vanilla
> ships 10,402 materials (1.9.0.42).

> **Deep-dive subpage:** [Rendering Pipeline](RenderingPipeline.md) ✅ — Models (`.xob` 15,903) →
> Materials (`.emat` 10,402: shader class `MatPBRMulti`/`MatPBR2Layers`, multi-layer base+mud+dirt via masks,
> real values) → Textures (`.edds` 29,137: channel-packed BCR/NMO/MCR, BC1–BC7) → Surfaces (`.gamemat`);
> runtime `ParametricMaterialInstanceComponent` overrides.

> **Practice page:** [Clothing Materials](ClothingMaterials.md): far hiding since 1.8, order of material
> overrides, mixed-up colour variants, `AlphaTest` at distance, dark fringe around leaves.

**Importance:** Important · **Modding complexity:** Intermediate · **Learning difficulty:** Medium
**Performance impact:** medium (shader/texture cost, draw calls) · **Depends on:** [11 Textures](../11_Textures/),
[06 Scripts](../06_Scripts/) (shader classes) · **Used by:** [12 Models](../12_Models/), [09 Terrain](../09_Terrain/).

---

## What it is
A **material** (`.emat`) defines the appearance of a surface: which **shader class** to use
(e.g. `MatPBRBasic`), its numeric **parameters** (color, roughness, metalness, blend/cull/sort),
and the **texture maps** it samples. A linked **`.gamemat`** (SurfaceProperties) defines the
*physical* surface — footstep sounds, bullet impact effects, friction.

## Why it exists
- Reuse one tuned surface across many models/terrain (shared metal, wood, flesh materials).
- Separate **look** (`.emat`) from **geometry** (`.xob`) and from **physical response** (`.gamemat`).
- Give artists PBR controls without writing shaders.

## How it works

### `.emat` structure (real example — `Assets/Animals/Apis/Data/Apis.emat`)
```
MatPBRBasic {                     // the shader/material CLASS
 Color 0.553 0.553 0.553 1        // params
 Cull none
 Sort decal
 BlendMode AlphaBlend
 RoughnessScale 0.957
 MetalnessScale 0
 DielectricReflectance 0.051
 SurfaceProperties "{DA94EA1E…}Common/Materials/Game/flesh.gamemat"   // physical surface
 BCRMap    "{6F06BF20…}…/Apis_BCR.edds"        // texture maps (references)
 OpacityMap "{2F528BD6…}…/Musca_domestica_A.edds"
}
```

### Shader/material classes
The root token names a material shader class (`MatPBRBasic`, decal/glass/foliage/terrain
variants…), defined engine-side and exposed to script. It dictates which parameters and map
slots exist.

### Texture-map conventions (packed maps)
Enfusion packs channels to save memory ([11 Textures](../11_Textures/)):
- **BCR** = Base Color + Roughness · **NMO** = Normal + Metalness + Occlusion ·
  **Opacity/Mask/DetailMask** maps · emissive/AO variants. `_SharedData/` holds common tiling maps
  reused across thousands of materials (the top dependency hubs in the DB are exactly these `.edds`).

### `.gamemat` (physical surface)
`SurfaceProperties` points to a `.gamemat` under `Common/Materials/Game/` (metal, wood, flesh,
dirt…) — this drives audio/impact/physics, independent of the visual look. Both matter: a wooden
crate needs a wood `.emat` *and* a wood `.gamemat`.

## Where it lives
`Assets/<domain>/.../*.emat` next to models; shared maps in `Assets/_SharedData/`; environment
materials in `Common/Materials/` and `Terrains/Common/`.

## Typical modding workflow
1. Create/duplicate a `.emat`, pick the right shader class for the surface type.
2. Assign your texture maps (BCR/NMO/…) and tune parameters (roughness, metalness, blend).
3. Set `SurfaceProperties` to a matching `.gamemat` (reuse vanilla ones).
4. Assign the material to your model's mesh sections ([12 Models](../12_Models/)).

## Engine limitations / notes
- Use the **right shader class** — opacity/decal/foliage need their specific material type, not
  `MatPBRBasic`, or blending/sorting breaks.
- Packed maps mean channels aren't where you'd expect (roughness in BCR alpha, metalness in NMO) —
  follow the vanilla map conventions.
- Forgetting `.gamemat` gives correct visuals but wrong footsteps/impacts.
- Reuse `_SharedData` tiling maps to keep memory/draw cost down.

## Can it be safely modified? / Inheritance preferred?
Make your **own** `.emat`; reuse vanilla `.gamemat` and shared maps by reference. Duplicate-and-tune
is normal for materials (they carry little logic to inherit).

## Real vanilla example
`Apis.emat` (`MatPBRBasic`, alpha-blended decal wings) references a `flesh.gamemat`, a `BCR` and an
`Opacity` map — a compact, complete material showing class + params + maps + physical surface.

---
_Sources: extracted `Apis.emat`; `Assets/_SharedData` reference hubs (`02_INDEX\catalog.db.refs`)._
